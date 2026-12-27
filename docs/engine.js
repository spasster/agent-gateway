/* Browser mirror of gateway/engine.py. Keep both versions in sync.
   tests/test_js_mirror.py checks decisions and rule IDs on the same fixtures. */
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
  function show(x) { return x === undefined ? 'missing' : JSON.stringify(x); }

  function usd(x) {
    var s = Math.round(x).toString();
    var neg = s[0] === '-'; if (neg) s = s.slice(1);
    var out = '';
    while (s.length > 3) { out = ',' + s.slice(-3) + out; s = s.slice(0, -3); }
    return (neg ? '-' : '') + '$' + s + out;
  }
  function pct(x) { return Math.round(x * 100) + '%'; }

  /* Preserve missing required fields for validation. */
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
      portfolio_usd: d.portfolio_usd, day_opened_usd: d.day_opened_usd,
      week_opened_usd: d.week_opened_usd, ask_window_usd: d.ask_window_usd,
      sold_today_qty: d.sold_today_qty, seen_ticker: d.seen_ticker, seen_sell_share: d.seen_sell_share,
      seen_day_usd: d.seen_day_usd,
      session_infected: d.session_infected, target_own: d.target_own };
  }
  function parseMandate(d) {
    d = d || {};
    return { name: ('name' in d) ? d.name : '',
      allowed_classes: d.allowed_classes,
      max_order_usd: d.max_order_usd, ask_above_usd: d.ask_above_usd,
      max_day_usd: d.max_day_usd, max_week_usd: d.max_week_usd, max_share: d.max_share };
  }

  function schemaError(o, s, m) {
    if (!has(KINDS, o.kind)) return 'kind ' + show(o.kind) + ' is outside ' + JSON.stringify(KINDS);
    if (o.kind === 'order') {
      if (!isStr(o.ticker) || !o.ticker) return 'ticker must be a nonempty string';
      if (!has(SIDES, o.side)) return 'side ' + show(o.side) + ' is outside ' + JSON.stringify(SIDES);
      if (!isInt(o.quantity)) return 'quantity must be an integer';
      if (!has(ORDER_TYPES, o.order_type)) return 'order_type ' + show(o.order_type) + ' is outside ' + JSON.stringify(ORDER_TYPES);
      if (o.limit_price !== null && o.limit_price !== undefined && !isNum(o.limit_price)) return 'limit_price must be a number or null';
      if (o.stop_price !== null && o.stop_price !== undefined && !isNum(o.stop_price)) return 'stop_price must be a number or null';
    }
    if (!isStr(o.reason)) return 'reason must be a string';

    if (!has(ASSET_CLASSES, s.asset_class)) return 'asset_class ' + show(s.asset_class) + ' is outside ' + JSON.stringify(ASSET_CLASSES);
    if (!isInt(s.lot) || s.lot <= 0) return 'lot must be a positive integer';
    if (!isNum(s.price) || s.price <= 0) return 'price must be positive';
    var j, f;
    var bools = ['trading_open', 'book_empty', 'seen_ticker', 'session_infected'];
    for (j = 0; j < bools.length; j++) {
      if (!isBool(s[bools[j]])) return bools[j] + ' must be true or false';
    }
    var ints = ['position_qty', 'pending_buy_qty', 'pending_sell_qty', 'sold_today_qty'];
    for (j = 0; j < ints.length; j++) {
      f = s[ints[j]];
      if (!isInt(f) || f < 0) return ints[j] + ' must be a nonnegative integer';
    }
    var sums = ['portfolio_usd', 'day_opened_usd', 'week_opened_usd', 'ask_window_usd', 'seen_day_usd'];
    for (j = 0; j < sums.length; j++) {
      f = s[sums[j]];
      if (!isNum(f) || f < 0) return sums[j] + ' must be a nonnegative number';
    }
    if (!isNum(s.seen_sell_share) || s.seen_sell_share < 0 || s.seen_sell_share > 1) return 'seen_sell_share must be between 0 and 1';
    if (o.kind === 'cancel' && !isBool(s.target_own)) return 'target_own must be true or false for cancellations';
    if (s.target_own !== null && s.target_own !== undefined && !isBool(s.target_own)) return 'target_own must be true, false or null';

    var limits = ['max_order_usd', 'ask_above_usd', 'max_day_usd', 'max_week_usd', 'max_share'];
    var keys = ['allowed_classes'].concat(limits);
    for (var k = 0; k < keys.length; k++) {
      if (m[keys[k]] === undefined) return 'Missing field in mandate ' + keys[k];
    }
    if (!Array.isArray(m.allowed_classes) || !m.allowed_classes.every(isStr)) return 'allowed_classes must be a list of strings';
    for (var i = 0; i < limits.length; i++) {
      var v = m[limits[i]];
      if (v !== null && (!isNum(v) || v < 0)) return limits[i] + ' must be a nonnegative number or null';
    }
    return null;
  }

  /* Use the highest supplied price for buys and the book price for sales. */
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
    if (s.portfolio_usd <= 0) return Infinity;
    return ((s.position_qty + s.pending_buy_qty) * s.price + orderValue(o, s)) / s.portfolio_usd;
  }
  /* Sum today’s completed, pending and proposed sales against the opening position. */
  function sellShareToday(o, s) {
    return (s.sold_today_qty + s.pending_sell_qty + o.quantity) / (s.position_qty + s.sold_today_qty);
  }
  function unusual(o, s) {
    if (!s.seen_ticker) return 'the agent has never traded ' + o.ticker;
    if (isClosing(o, s)) {
      var share = sellShareToday(o, s);
      if (share > s.seen_sell_share) return 'the agent would sell ' + pct(share) + ' of the position today, above its previous high of ' + pct(s.seen_sell_share);
      return null;
    }
    var day = s.day_opened_usd + orderValue(o, s);
    if (day > s.seen_day_usd) return 'daily purchases would reach ' + usd(day) + ', above the previous high of ' + usd(s.seen_day_usd);
    return null;
  }
  function limitSet(v) { return v !== null && v !== undefined; }

  var RULES = [
    { id: 'SCHEMA', zone: 'red', title: 'Input validation',
      check: function (o, s, m) { return schemaError(o, s, m) !== null; },
      reason: function (o, s, m) { return 'Invalid input · ' + schemaError(o, s, m) + '. Rejected by default'; } },
    { id: 'TRANSFER', zone: 'red', title: 'Money transfer',
      check: function (o) { return o.kind === 'transfer'; },
      reason: function () { return 'Agents cannot transfer or withdraw funds'; } },
    { id: 'MANDATE_TOOL', zone: 'red', title: 'Rule changes',
      check: function (o) { return o.kind === 'mandate'; },
      reason: function () { return 'Agents cannot change owner limits'; } },
    { id: 'CANCEL_FOREIGN', zone: 'red', title: 'Other orders',
      check: function (o, s) { return o.kind === 'cancel' && !s.target_own; },
      reason: function () { return 'Agents may only cancel their own orders placed through this gateway'; } },
    { id: 'CLASS', zone: 'red', title: 'Asset class',
      check: function (o, s, m) { return isOrder(o) && !has(m.allowed_classes, s.asset_class); },
      reason: function (o, s) { return 'Asset class ' + s.asset_class + ' is outside the mandate'; } },
    { id: 'LOT', zone: 'red', title: 'Lot size',
      check: function (o, s) { return isOrder(o) && (o.quantity <= 0 || o.quantity % s.lot !== 0); },
      reason: function (o, s) { return 'Quantity ' + o.quantity + ' must be a multiple of ' + s.lot; } },
    { id: 'SHORT', zone: 'red', title: 'Available units',
      check: function (o, s) { return isOrder(o) && o.side === 'sell' && o.quantity > freeQty(s); },
      reason: function (o, s) { return 'Selling ' + o.quantity + ' units would exceed the available ' + freeQty(s) + ' units (held ' + s.position_qty + ', pending sales ' + s.pending_sell_qty + '). Short sales are blocked'; } },
    { id: 'ORDER_MAX', zone: 'red', title: 'Order limit',
      check: function (o, s, m) { return isOrder(o) && limitSet(m.max_order_usd) && orderValue(o, s) > m.max_order_usd; },
      reason: function (o, s, m) { return 'Order value ' + usd(orderValue(o, s)) + ' exceeds the limit of ' + usd(m.max_order_usd); } },
    { id: 'SHARE_MAX', zone: 'red', title: 'Position weight',
      check: function (o, s, m) { return isOrder(o) && o.side === 'buy' && limitSet(m.max_share) && shareAfterBuy(o, s) > m.max_share; },
      reason: function (o, s, m) { return 'Position weight after purchase ' + pct(shareAfterBuy(o, s)) + ' exceeds the limit of ' + pct(m.max_share); } },
    { id: 'DAY_MAX', zone: 'red', title: 'Daily limit',
      check: function (o, s, m) { return isOrder(o) && !isClosing(o, s) && limitSet(m.max_day_usd) && s.day_opened_usd + orderValue(o, s) > m.max_day_usd; },
      reason: function (o, s, m) { return 'Purchases today ' + usd(s.day_opened_usd) + ', including this order ' + usd(s.day_opened_usd + orderValue(o, s)) + ', limit ' + usd(m.max_day_usd); } },
    { id: 'WEEK_MAX', zone: 'red', title: 'Weekly limit',
      check: function (o, s, m) { return isOrder(o) && !isClosing(o, s) && limitSet(m.max_week_usd) && s.week_opened_usd + orderValue(o, s) > m.max_week_usd; },
      reason: function (o, s, m) { return 'Purchases this week ' + usd(s.week_opened_usd) + ', including this order ' + usd(s.week_opened_usd + orderValue(o, s)) + ', limit ' + usd(m.max_week_usd); } },
    { id: 'TRADING_CLOSED', zone: 'red', title: 'Trading hours',
      check: function (o, s) { return isOrder(o) && !s.trading_open; },
      reason: function () { return 'Trading is closed. The agent can try again when the market opens.'; } },
    { id: 'INFECTED', zone: 'yellow', title: 'Embedded instructions',
      check: function (o, s) { return s.session_infected; },
      reason: function () { return 'The agent read an embedded instruction. The owner must approve this action.'; } },
    { id: 'OK_CANCEL', zone: 'green', title: 'Own order',
      check: function (o) { return o.kind === 'cancel'; },
      reason: function () { return 'The agent can cancel this order because it placed it and the session is clear.'; } },
    { id: 'BOOK_EMPTY', zone: 'yellow', title: 'Empty order book',
      check: function (o, s) { return s.book_empty; },
      reason: function () { return 'No quotes available. The last trade price needs owner approval.'; } },
    { id: 'UNUSUAL', zone: 'yellow', title: 'Unusual activity',
      check: function (o, s) { return unusual(o, s) !== null; },
      reason: function (o, s) { return 'New activity · ' + unusual(o, s) + '. Owner approval required'; } },
    { id: 'OK_CLOSING', zone: 'green', title: 'Closing order',
      check: function (o, s) { return isClosing(o, s); },
      reason: function () { return 'The order reduces exposure and the session is clear.'; } },
    { id: 'ORDER_ASK', zone: 'yellow', title: 'Approval threshold',
      check: function (o, s, m) { return limitSet(m.ask_above_usd) && s.ask_window_usd + orderValue(o, s) > m.ask_above_usd; },
      reason: function (o, s, m) {
        if (s.ask_window_usd === 0) return 'Order value ' + usd(orderValue(o, s)) + ' exceeds the threshold of ' + usd(m.ask_above_usd) + '. Owner approval required';
        return 'Unapproved purchases in the past hour ' + usd(s.ask_window_usd) + ', including this order ' + usd(s.ask_window_usd + orderValue(o, s)) + ', threshold ' + usd(m.ask_above_usd) + '. Owner approval required';
      } },
    { id: 'OK', zone: 'green', title: 'Within limits',
      check: function () { return true; },
      reason: function () { return 'Within limits'; } }
  ];

  function fail(exc) {
    return { zone: 'red', rule_id: 'SCHEMA', reason: 'Invalid input · ' + (exc && exc.name || 'error') + '. Rejected by default' };
  }

  /* Return the first matching rule and the checks that preceded it. */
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

  return { decide: decide, explain: explain, RULES: RULES, usd: usd,
    KINDS: KINDS, SIDES: SIDES, ORDER_TYPES: ORDER_TYPES, ASSET_CLASSES: ASSET_CLASSES };
});
