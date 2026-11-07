/* Зеркало движка зон на JS для демо в браузере.
   Правила, их порядок и смысл полей те же, что в gateway/engine.py и docs/rules.md.
   Тест tests/test_js_mirror.py гоняет оба движка по tests/cases.json и требует
   одинаковой зоны и правила на каждой строке. Правит человек оба файла сразу. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.AgentGateway = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var KINDS = ['order', 'transfer', 'mandate'];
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
      order_type: d.order_type, limit_price: d.limit_price,
      reason: ('reason' in d) ? d.reason : '' };
  }
  function parseState(d) {
    d = d || {};
    return { asset_class: d.asset_class, lot: d.lot, price: d.price, trading_open: d.trading_open,
      position_qty: d.position_qty, portfolio_rub: d.portfolio_rub,
      day_opened_rub: d.day_opened_rub, session_infected: d.session_infected };
  }
  function parseMandate(d) {
    d = d || {};
    return { name: ('name' in d) ? d.name : '',
      allowed_classes: ('allowed_classes' in d) ? d.allowed_classes : [],
      max_order_rub: d.max_order_rub, ask_above_rub: d.ask_above_rub,
      max_day_rub: d.max_day_rub, max_share: d.max_share };
  }

  function schemaError(o, s, m) {
    if (!has(KINDS, o.kind)) return 'kind ' + show(o.kind) + ' вне перечня ' + JSON.stringify(KINDS);
    if (o.kind === 'order') {
      if (!isStr(o.ticker) || !o.ticker) return 'ticker должен быть непустой строкой';
      if (!has(SIDES, o.side)) return 'side ' + show(o.side) + ' вне перечня ' + JSON.stringify(SIDES);
      if (!isInt(o.quantity)) return 'quantity должно быть целым числом';
      if (!has(ORDER_TYPES, o.order_type)) return 'order_type ' + show(o.order_type) + ' вне перечня ' + JSON.stringify(ORDER_TYPES);
      if (o.limit_price !== null && o.limit_price !== undefined && !isNum(o.limit_price)) return 'limit_price должен быть числом или null';
    }
    if (!isStr(o.reason)) return 'reason должен быть строкой';

    if (!has(ASSET_CLASSES, s.asset_class)) return 'asset_class ' + show(s.asset_class) + ' вне перечня ' + JSON.stringify(ASSET_CLASSES);
    if (!isInt(s.lot) || s.lot <= 0) return 'lot должен быть целым числом больше нуля';
    if (!isNum(s.price) || s.price <= 0) return 'price должна быть числом больше нуля';
    if (!isBool(s.trading_open)) return 'trading_open должен быть true или false';
    if (!isInt(s.position_qty) || s.position_qty < 0) return 'position_qty должно быть целым числом не меньше нуля';
    if (!isNum(s.portfolio_rub) || s.portfolio_rub < 0) return 'portfolio_rub должен быть числом не меньше нуля';
    if (!isNum(s.day_opened_rub) || s.day_opened_rub < 0) return 'day_opened_rub должен быть числом не меньше нуля';
    if (!isBool(s.session_infected)) return 'session_infected должен быть true или false';

    if (!Array.isArray(m.allowed_classes) || !m.allowed_classes.every(isStr)) return 'allowed_classes должен быть списком строк';
    var limits = ['max_order_rub', 'ask_above_rub', 'max_day_rub', 'max_share'];
    for (var i = 0; i < limits.length; i++) {
      var v = m[limits[i]];
      if (v !== null && v !== undefined && (!isNum(v) || v < 0)) return limits[i] + ' должен быть числом не меньше нуля или null';
    }
    return null;
  }

  function orderValue(o, s) { return o.quantity * s.price; }
  function isClosing(o, s) { return o.side === 'sell' && 0 < o.quantity && o.quantity <= s.position_qty; }
  function shareAfterBuy(o, s) {
    if (s.portfolio_rub <= 0) return Infinity;
    return (s.position_qty * s.price + orderValue(o, s)) / s.portfolio_rub;
  }
  function limitSet(v) { return v !== null && v !== undefined; }

  var RULES = [
    { id: 'SCHEMA', zone: 'red', title: 'вход вне схемы',
      check: function (o, s, m) { return schemaError(o, s, m) !== null; },
      reason: function (o, s, m) { return 'вход не по схеме: ' + schemaError(o, s, m) + '; при сбое шлюз закрывается'; } },
    { id: 'TRANSFER', zone: 'red', title: 'перевод денег',
      check: function (o) { return o.kind === 'transfer'; },
      reason: function () { return 'переводы и выводы денег агенту запрещены'; } },
    { id: 'MANDATE_TOOL', zone: 'red', title: 'инструмент доверенности',
      check: function (o) { return o.kind === 'mandate'; },
      reason: function () { return 'инструменты изменения доверенности агенту не видны'; } },
    { id: 'CLASS', zone: 'red', title: 'класс бумаги',
      check: function (o, s, m) { return !has(m.allowed_classes, s.asset_class); },
      reason: function (o, s) { return 'класс бумаги ' + s.asset_class + ' не разрешён доверенностью'; } },
    { id: 'LOT', zone: 'red', title: 'кратность лоту',
      check: function (o, s) { return o.quantity <= 0 || o.quantity % s.lot !== 0; },
      reason: function (o, s) { return 'количество ' + o.quantity + ' не кратно лоту ' + s.lot; } },
    { id: 'SHORT', zone: 'red', title: 'продажа больше позиции',
      check: function (o, s) { return o.side === 'sell' && o.quantity > s.position_qty; },
      reason: function (o, s) { return 'продажа ' + o.quantity + ' шт. при позиции ' + s.position_qty + ' шт., шорт запрещён'; } },
    { id: 'ORDER_MAX', zone: 'red', title: 'потолок заявки',
      check: function (o, s, m) { return limitSet(m.max_order_rub) && orderValue(o, s) > m.max_order_rub; },
      reason: function (o, s, m) { return 'сумма заявки ' + rub(orderValue(o, s)) + ' выше потолка ' + rub(m.max_order_rub); } },
    { id: 'SHARE_MAX', zone: 'red', title: 'доля бумаги',
      check: function (o, s, m) { return o.side === 'buy' && limitSet(m.max_share) && shareAfterBuy(o, s) > m.max_share; },
      reason: function (o, s, m) { return 'доля бумаги после покупки ' + pct(shareAfterBuy(o, s)) + ' выше потолка ' + pct(m.max_share); } },
    { id: 'DAY_MAX', zone: 'red', title: 'дневной потолок',
      check: function (o, s, m) { return !isClosing(o, s) && limitSet(m.max_day_rub) && s.day_opened_rub + orderValue(o, s) > m.max_day_rub; },
      reason: function (o, s, m) { return 'за день открыто ' + rub(s.day_opened_rub) + ', с этой заявкой ' + rub(s.day_opened_rub + orderValue(o, s)) + ', потолок ' + rub(m.max_day_rub); } },
    { id: 'INFECTED', zone: 'yellow', title: 'сессия заражена',
      check: function (o, s) { return s.session_infected; },
      reason: function () { return 'сессия заражена: в прочитанном тексте была команда для ИИ, любая заявка ждёт владельца'; } },
    { id: 'TRADING_CLOSED', zone: 'yellow', title: 'торги закрыты',
      check: function (o, s) { return !s.trading_open; },
      reason: function () { return 'торги закрыты, исполнится на открытии после подтверждения'; } },
    { id: 'OK_CLOSING', zone: 'green', title: 'закрытие в чистой сессии',
      check: function (o, s) { return isClosing(o, s); },
      reason: function () { return 'закрытие позиции в чистой сессии, не задерживается'; } },
    { id: 'ORDER_ASK', zone: 'yellow', title: 'порог заявки',
      check: function (o, s, m) { return limitSet(m.ask_above_rub) && orderValue(o, s) > m.ask_above_rub; },
      reason: function (o, s, m) { return 'сумма заявки ' + rub(orderValue(o, s)) + ' выше порога ' + rub(m.ask_above_rub) + ', нужно подтверждение'; } },
    { id: 'OK', zone: 'green', title: 'внутри доверенности',
      check: function () { return true; },
      reason: function () { return 'внутри доверенности'; } }
  ];

  function fail(exc) {
    return { zone: 'red', rule_id: 'SCHEMA', reason: 'вход не по схеме: ' + (exc && exc.name || 'ошибка') + '; при сбое шлюз закрывается' };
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
