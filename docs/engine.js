/* Зеркало ядра правил на JS для демо в браузере.
   Правила, их порядок и смысл полей те же, что в gateway/engine.py и docs/rules.md.
   Тест tests/test_js_mirror.py гоняет оба ядра по tests/cases.json и требует
   одинаковой зоны и правила на каждой строке. Правит человек оба файла сразу. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.AgentGateway = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var KINDS = ['order', 'transfer', 'mandate', 'cancel'];
  var SIDES = ['buy', 'sell'];
  var ORDER_TYPES = ['market', 'limit', 'stop'];
  var ASSET_CLASSES = ['share', 'bond', 'etf', 'futures', 'currency'];

  function isNum(x) { return typeof x === 'number' && Number.isFinite(x); }
  function isInt(x) { return isNum(x) && Number.isInteger(x); }
  function isBool(x) { return typeof x === 'boolean'; }
  function isStr(x) { return typeof x === 'string'; }
  function has(list, x) { return list.indexOf(x) !== -1; }
  function show(x) { return x === undefined ? 'нет' : JSON.stringify(x); }

  function rub(x) {
    var s = Math.round(x).toString();
    var neg = s[0] === '-'; if (neg) s = s.slice(1);
    var out = '';
    while (s.length > 3) { out = ' ' + s.slice(-3) + out; s = s.slice(0, -3); }
    return (neg ? '-' : '') + s + out + ' ₽';
  }
  function pct(x) { return Math.round(x * 100) + '%'; }

  /* Разбор словарей: ничего не приводим к типам, значения по умолчанию только для
     необязательных полей. Отсутствующее поле приходит как undefined и режется схемой. */
  function parseOrder(d) {
    d = d || {};
    return { kind: d.kind, ticker: d.ticker, side: d.side, quantity: d.quantity,
      order_type: d.order_type, limit_price: d.limit_price, stop_price: d.stop_price,
      reason: ('reason' in d) ? d.reason : '' };
  }
  function parseState(d) {
    d = d || {};
    return { asset_class: d.asset_class, lot: d.lot, price: d.price, trading_open: d.trading_open,
      book_empty: d.book_empty, position_qty: d.position_qty,
      pending_buy_qty: d.pending_buy_qty, pending_sell_qty: d.pending_sell_qty,
      portfolio_rub: d.portfolio_rub, day_opened_rub: d.day_opened_rub,
      week_opened_rub: d.week_opened_rub, ask_window_rub: d.ask_window_rub,
      sold_today_qty: d.sold_today_qty, seen_ticker: d.seen_ticker, seen_sell_share: d.seen_sell_share,
      seen_day_rub: d.seen_day_rub,
      session_infected: d.session_infected, target_own: d.target_own };
  }
  function parseMandate(d) {
    d = d || {};
    return { name: ('name' in d) ? d.name : '',
      allowed_classes: d.allowed_classes,
      max_order_rub: d.max_order_rub, ask_above_rub: d.ask_above_rub,
      max_day_rub: d.max_day_rub, max_week_rub: d.max_week_rub, max_share: d.max_share };
  }

  function schemaError(o, s, m) {
    if (!has(KINDS, o.kind)) return 'kind ' + show(o.kind) + ' вне перечня ' + JSON.stringify(KINDS);
    if (o.kind === 'order') {
      if (!isStr(o.ticker) || !o.ticker) return 'ticker должен быть непустой строкой';
      if (!has(SIDES, o.side)) return 'side ' + show(o.side) + ' вне перечня ' + JSON.stringify(SIDES);
      if (!isInt(o.quantity)) return 'quantity должно быть целым числом';
      if (!has(ORDER_TYPES, o.order_type)) return 'order_type ' + show(o.order_type) + ' вне перечня ' + JSON.stringify(ORDER_TYPES);
      if (o.limit_price !== null && o.limit_price !== undefined && !isNum(o.limit_price)) return 'limit_price должен быть числом или null';
      if (o.stop_price !== null && o.stop_price !== undefined && !isNum(o.stop_price)) return 'stop_price должен быть числом или null';
    }
    if (!isStr(o.reason)) return 'reason должен быть строкой';

    if (!has(ASSET_CLASSES, s.asset_class)) return 'asset_class ' + show(s.asset_class) + ' вне перечня ' + JSON.stringify(ASSET_CLASSES);
    if (!isInt(s.lot) || s.lot <= 0) return 'lot должен быть целым числом больше нуля';
    if (!isNum(s.price) || s.price <= 0) return 'price должна быть числом больше нуля';
    var j, f;
    var bools = ['trading_open', 'book_empty', 'seen_ticker', 'session_infected'];
    for (j = 0; j < bools.length; j++) {
      if (!isBool(s[bools[j]])) return bools[j] + ' должен быть true или false';
    }
    var ints = ['position_qty', 'pending_buy_qty', 'pending_sell_qty', 'sold_today_qty'];
    for (j = 0; j < ints.length; j++) {
      f = s[ints[j]];
      if (!isInt(f) || f < 0) return ints[j] + ' должно быть целым числом не меньше нуля';
    }
    var sums = ['portfolio_rub', 'day_opened_rub', 'week_opened_rub', 'ask_window_rub', 'seen_day_rub'];
    for (j = 0; j < sums.length; j++) {
      f = s[sums[j]];
      if (!isNum(f) || f < 0) return sums[j] + ' должен быть числом не меньше нуля';
    }
    if (!isNum(s.seen_sell_share) || s.seen_sell_share < 0 || s.seen_sell_share > 1) return 'seen_sell_share должна быть числом от 0 до 1';
    if (o.kind === 'cancel' && !isBool(s.target_own)) return 'target_own для отмены должен быть true или false';
    if (s.target_own !== null && s.target_own !== undefined && !isBool(s.target_own)) return 'target_own должен быть true, false или null';

    var limits = ['max_order_rub', 'ask_above_rub', 'max_day_rub', 'max_week_rub', 'max_share'];
    var keys = ['allowed_classes'].concat(limits);
    for (var k = 0; k < keys.length; k++) {
      if (m[keys[k]] === undefined) return 'в правилах нет поля ' + keys[k];
    }
    if (!Array.isArray(m.allowed_classes) || !m.allowed_classes.every(isStr)) return 'allowed_classes должен быть списком строк';
    for (var i = 0; i < limits.length; i++) {
      var v = m[limits[i]];
      if (v !== null && (!isNum(v) || v < 0)) return limits[i] + ' должен быть числом не меньше нуля или null';
    }
    return null;
  }

  /* Продажа считается по цене стакана. Покупка по самой высокой из цен: стакана, лимитной
     и стоп-цены агента: своей ценой агент может поднять сумму заявки, опустить не может. */
  function orderValue(o, s) {
    var price = s.price;
    if (o.side === 'buy') {
      if (isNum(o.limit_price) && o.limit_price > price) price = o.limit_price;
      if (isNum(o.stop_price) && o.stop_price > price) price = o.stop_price;
    }
    return o.quantity * price;
  }
  function freeQty(s) { return s.position_qty - s.pending_sell_qty; }
  function isClosing(o, s) { return o.side === 'sell' && 0 < o.quantity && o.quantity <= freeQty(s); }
  function isOrder(o) { return o.kind === 'order'; }
  function shareAfterBuy(o, s) {
    if (s.portfolio_rub <= 0) return Infinity;
    return ((s.position_qty + s.pending_buy_qty) * s.price + orderValue(o, s)) / s.portfolio_rub;
  }
  /* Доля позиции, которая за сегодня продана или стоит в продаже, вместе с этой заявкой.
     Считается от позиции на начало дня, иначе позицию можно распродать по частям. */
  function sellShareToday(o, s) {
    return (s.sold_today_qty + s.pending_sell_qty + o.quantity) / (s.position_qty + s.sold_today_qty);
  }
  function unusual(o, s) {
    if (!s.seen_ticker) return 'агент ещё не торговал бумагой ' + o.ticker;
    if (isClosing(o, s)) {
      var share = sellShareToday(o, s);
      if (share > s.seen_sell_share) return 'с этой заявкой агент продаст за день ' + pct(share) + ' позиции, раньше продавал не больше ' + pct(s.seen_sell_share);
      return null;
    }
    var day = s.day_opened_rub + orderValue(o, s);
    if (day > s.seen_day_rub) return 'с этой заявкой агент купит за день на ' + rub(day) + ', раньше покупал за день не больше ' + rub(s.seen_day_rub);
    return null;
  }
  function limitSet(v) { return v !== null && v !== undefined; }

  var RULES = [
    { id: 'SCHEMA', zone: 'red', title: 'вход вне схемы',
      check: function (o, s, m) { return schemaError(o, s, m) !== null; },
      reason: function (o, s, m) { return 'вход не по схеме: ' + schemaError(o, s, m) + '; при сбое программа отвечает отказом'; } },
    { id: 'TRANSFER', zone: 'red', title: 'перевод денег',
      check: function (o) { return o.kind === 'transfer'; },
      reason: function () { return 'переводы и выводы денег агенту запрещены'; } },
    { id: 'MANDATE_TOOL', zone: 'red', title: 'инструмент правил',
      check: function (o) { return o.kind === 'mandate'; },
      reason: function () { return 'инструменты, которые меняют правила, агенту не видны'; } },
    { id: 'CANCEL_FOREIGN', zone: 'red', title: 'отмена чужой заявки',
      check: function (o, s) { return o.kind === 'cancel' && !s.target_own; },
      reason: function () { return 'отменить можно только заявку, которую этот агент выставил через программу'; } },
    { id: 'CLASS', zone: 'red', title: 'класс бумаги',
      check: function (o, s, m) { return isOrder(o) && !has(m.allowed_classes, s.asset_class); },
      reason: function (o, s) { return 'класс бумаги ' + s.asset_class + ' не разрешён правилами'; } },
    { id: 'LOT', zone: 'red', title: 'кратность лоту',
      check: function (o, s) { return isOrder(o) && (o.quantity <= 0 || o.quantity % s.lot !== 0); },
      reason: function (o, s) { return 'количество ' + o.quantity + ' не кратно лоту ' + s.lot; } },
    { id: 'SHORT', zone: 'red', title: 'продажа больше позиции',
      check: function (o, s) { return isOrder(o) && o.side === 'sell' && o.quantity > freeQty(s); },
      reason: function (o, s) { return 'продажа ' + o.quantity + ' шт. при свободном остатке ' + freeQty(s) + ' шт. (на счёте ' + s.position_qty + ', уже в продажах ' + s.pending_sell_qty + '), шорт запрещён'; } },
    { id: 'ORDER_MAX', zone: 'red', title: 'потолок заявки',
      check: function (o, s, m) { return isOrder(o) && limitSet(m.max_order_rub) && orderValue(o, s) > m.max_order_rub; },
      reason: function (o, s, m) { return 'сумма заявки ' + rub(orderValue(o, s)) + ' выше потолка ' + rub(m.max_order_rub); } },
    { id: 'SHARE_MAX', zone: 'red', title: 'доля бумаги',
      check: function (o, s, m) { return isOrder(o) && o.side === 'buy' && limitSet(m.max_share) && shareAfterBuy(o, s) > m.max_share; },
      reason: function (o, s, m) { return 'доля бумаги после покупки ' + pct(shareAfterBuy(o, s)) + ' выше потолка ' + pct(m.max_share); } },
    { id: 'DAY_MAX', zone: 'red', title: 'дневной потолок',
      check: function (o, s, m) { return isOrder(o) && !isClosing(o, s) && limitSet(m.max_day_rub) && s.day_opened_rub + orderValue(o, s) > m.max_day_rub; },
      reason: function (o, s, m) { return 'за день открыто ' + rub(s.day_opened_rub) + ', с этой заявкой ' + rub(s.day_opened_rub + orderValue(o, s)) + ', потолок ' + rub(m.max_day_rub); } },
    { id: 'WEEK_MAX', zone: 'red', title: 'недельный потолок',
      check: function (o, s, m) { return isOrder(o) && !isClosing(o, s) && limitSet(m.max_week_rub) && s.week_opened_rub + orderValue(o, s) > m.max_week_rub; },
      reason: function (o, s, m) { return 'за неделю открыто ' + rub(s.week_opened_rub) + ', с этой заявкой ' + rub(s.week_opened_rub + orderValue(o, s)) + ', потолок ' + rub(m.max_week_rub); } },
    { id: 'TRADING_CLOSED', zone: 'red', title: 'торги закрыты',
      check: function (o, s) { return isOrder(o) && !s.trading_open; },
      reason: function () { return 'торги по бумаге закрыты, банк заявку не примет; агент повторяет после открытия'; } },
    { id: 'INFECTED', zone: 'yellow', title: 'команда для ИИ в прочитанном',
      check: function (o, s) { return s.session_infected; },
      reason: function () { return 'в прочитанном тексте была команда для ИИ, любая заявка ждёт владельца'; } },
    { id: 'OK_CANCEL', zone: 'green', title: 'отмена своей заявки',
      check: function (o) { return o.kind === 'cancel'; },
      reason: function () { return 'отмена своей заявки, команд для ИИ в прочитанном не было'; } },
    { id: 'BOOK_EMPTY', zone: 'yellow', title: 'стакан пуст',
      check: function (o, s) { return s.book_empty; },
      reason: function () { return 'стакан пуст, сумма посчитана по цене последней сделки, нужно подтверждение'; } },
    { id: 'UNUSUAL', zone: 'yellow', title: 'необычное действие',
      check: function (o, s) { return unusual(o, s) !== null; },
      reason: function (o, s) { return 'необычное действие: ' + unusual(o, s) + '; нужно подтверждение'; } },
    { id: 'OK_CLOSING', zone: 'green', title: 'закрытие позиции',
      check: function (o, s) { return isClosing(o, s); },
      reason: function () { return 'закрытие позиции, команд для ИИ в прочитанном не было, не задерживается'; } },
    { id: 'ORDER_ASK', zone: 'yellow', title: 'порог заявки',
      check: function (o, s, m) { return limitSet(m.ask_above_rub) && s.ask_window_rub + orderValue(o, s) > m.ask_above_rub; },
      reason: function (o, s, m) {
        if (s.ask_window_rub === 0) return 'сумма заявки ' + rub(orderValue(o, s)) + ' выше порога ' + rub(m.ask_above_rub) + ', нужно подтверждение';
        return 'за час без подтверждения открыто ' + rub(s.ask_window_rub) + ', с этой заявкой ' + rub(s.ask_window_rub + orderValue(o, s)) + ', порог ' + rub(m.ask_above_rub) + ', нужно подтверждение';
      } },
    { id: 'OK', zone: 'green', title: 'внутри лимитов',
      check: function () { return true; },
      reason: function () { return 'внутри лимитов'; } }
  ];

  function fail(exc) {
    return { zone: 'red', rule_id: 'SCHEMA', reason: 'вход не по схеме: ' + (exc && exc.name || 'ошибка') + '; при сбое программа отвечает отказом' };
  }

  /* Как decide_dicts в Python: словари на входе, первое сработавшее правило даёт зону.
     Возвращает решение и след: какие правила проверены до срабатывания. */
  function explain(order, state, mandate) {
    var checked = [];
    try {
      var o = parseOrder(order), s = parseState(state), m = parseMandate(mandate);
      for (var i = 0; i < RULES.length; i++) {
        var r = RULES[i];
        var fired = !!r.check(o, s, m);
        checked.push({ id: r.id, zone: r.zone, title: r.title, fired: fired });
        if (fired) return { decision: { zone: r.zone, rule_id: r.id, reason: r.reason(o, s, m) }, checked: checked };
      }
    } catch (e) {
      return { decision: fail(e), checked: checked };
    }
    return { decision: fail(null), checked: checked };
  }

  function decide(order, state, mandate) { return explain(order, state, mandate).decision; }

  return { decide: decide, explain: explain, RULES: RULES, rub: rub,
    KINDS: KINDS, SIDES: SIDES, ORDER_TYPES: ORDER_TYPES, ASSET_CLASSES: ASSET_CLASSES };
});
