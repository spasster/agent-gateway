"""Stateless, offline rule engine. The first matching rule in docs/rules.md wins.

Invalid input and exceptions return a SCHEMA rejection.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from gateway.models import (
    ASSET_CLASSES, KINDS, MANDATE_KEYS, MISSING, ORDER_TYPES, SIDES, Decision, Mandate, Order, State, Zone,
)

# Input validation


def _is_num(x: Any) -> bool:
    """A finite number, excluding booleans, infinity and NaN."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return False
    try:
        return math.isfinite(float(x))
    except OverflowError:
        return False


def _is_int(x: Any) -> bool:
    return isinstance(x, int) and not isinstance(x, bool) and _is_num(x)


def schema_error(order: Order, state: State, mandate: Mandate) -> str | None:
    """Return the first validation error or None."""
    if order.kind not in KINDS:
        return f"kind {order.kind!r} is outside {list(KINDS)}"
    if order.kind == "order":
        if not isinstance(order.ticker, str) or not order.ticker:
            return "ticker must be a nonempty string"
        if order.side not in SIDES:
            return f"side {order.side!r} is outside {list(SIDES)}"
        if not _is_int(order.quantity):
            return "quantity must be an integer"
        if order.order_type not in ORDER_TYPES:
            return f"order_type {order.order_type!r} is outside {list(ORDER_TYPES)}"
        for name in ("limit_price", "stop_price"):
            v = getattr(order, name)
            if v is not None and not _is_num(v):
                return f"{name} must be a number or null"
    if not isinstance(order.reason, str):
        return "reason must be a string"

    if state.asset_class not in ASSET_CLASSES:
        return f"asset_class {state.asset_class!r} is outside {list(ASSET_CLASSES)}"
    if not _is_int(state.lot) or state.lot <= 0:
        return "lot must be a positive integer"
    if not _is_num(state.price) or state.price <= 0:
        return "price must be positive"
    for name in ("trading_open", "book_empty", "seen_ticker", "session_infected"):
        if not isinstance(getattr(state, name), bool):
            return f"{name} must be true or false"
    for name in ("position_qty", "pending_buy_qty", "pending_sell_qty", "sold_today_qty"):
        v = getattr(state, name)
        if not _is_int(v) or v < 0:
            return f"{name} must be a nonnegative integer"
    for name in ("portfolio_rub", "day_opened_rub", "week_opened_rub", "ask_window_rub", "seen_day_rub"):
        v = getattr(state, name)
        if not _is_num(v) or v < 0:
            return f"{name} must be a nonnegative number"
    if not _is_num(state.seen_sell_share) or not 0 <= state.seen_sell_share <= 1:
        return "seen_sell_share must be between 0 and 1"
    if order.kind == "cancel" and not isinstance(state.target_own, bool):
        return "target_own must be true or false for cancellations"
    if state.target_own is not None and not isinstance(state.target_own, bool):
        return "target_own must be true, false or null"

    for name in MANDATE_KEYS:
        if getattr(mandate, name) is MISSING:
            return f"Missing field in mandate {name}"
    if not isinstance(mandate.allowed_classes, (list, tuple)) or not all(
        isinstance(c, str) for c in mandate.allowed_classes
    ):
        return "allowed_classes must be a list of strings"
    for name in MANDATE_KEYS[1:]:
        v = getattr(mandate, name)
        if v is not None and (not _is_num(v) or v < 0):
            return f"{name} must be a nonnegative number or null"
    return None


# Derived quantities


def order_value(order: Order, state: State) -> float:
    """Use the book price for sales and the highest supplied price for buys."""
    price = state.price
    if order.side == "buy":
        price = max([price, *(p for p in (order.limit_price, order.stop_price) if p is not None)])
    return order.quantity * price


def free_qty(state: State) -> int:
    """Units still available after accounting for pending sell orders."""
    return state.position_qty - state.pending_sell_qty


def is_closing(order: Order, state: State) -> bool:
    """A sale that reduces or closes an existing position."""
    return order.side == "sell" and 0 < order.quantity <= free_qty(state)


def share_after_buy(order: Order, state: State) -> float:
    """Portfolio weight after the purchase, including pending buys."""
    if state.portfolio_rub <= 0:
        return float("inf")
    held = (state.position_qty + state.pending_buy_qty) * state.price
    return (held + order_value(order, state)) / state.portfolio_rub


def sell_share_today(order: Order, state: State) -> float:
    """Count today’s filled, pending and proposed sales against the opening position."""
    gone = state.sold_today_qty + state.pending_sell_qty + order.quantity
    return gone / (state.position_qty + state.sold_today_qty)


def _rub(x: float) -> str:
    """Format a ruble amount for the decision message."""
    return f"₽{x:,.0f}"


# Ordered checks

Check = Callable[[Order, State, Mandate], bool]
Reason = Callable[[Order, State, Mandate], str]


@dataclass(frozen=True)
class Rule:
    id: str
    zone: Zone
    check: Check
    reason: Reason


def _r_schema(o: Order, s: State, m: Mandate) -> bool:
    return schema_error(o, s, m) is not None


def _r_transfer(o: Order, s: State, m: Mandate) -> bool:
    return o.kind == "transfer"


def _r_mandate_tool(o: Order, s: State, m: Mandate) -> bool:
    return o.kind == "mandate"


def _r_cancel_foreign(o: Order, s: State, m: Mandate) -> bool:
    return o.kind == "cancel" and not s.target_own


def _r_ok_cancel(o: Order, s: State, m: Mandate) -> bool:
    return o.kind == "cancel"


def _order_only(check: Check) -> Check:
    """Restrict this check to new orders, excluding cancellations."""
    return lambda o, s, m: o.kind == "order" and check(o, s, m)


def _r_class(o: Order, s: State, m: Mandate) -> bool:
    return s.asset_class not in m.allowed_classes


def _r_lot(o: Order, s: State, m: Mandate) -> bool:
    return o.quantity <= 0 or o.quantity % s.lot != 0


def _r_short(o: Order, s: State, m: Mandate) -> bool:
    return o.side == "sell" and o.quantity > free_qty(s)


def _r_order_max(o: Order, s: State, m: Mandate) -> bool:
    return m.max_order_rub is not None and order_value(o, s) > m.max_order_rub


def _r_share_max(o: Order, s: State, m: Mandate) -> bool:
    return o.side == "buy" and m.max_share is not None and share_after_buy(o, s) > m.max_share


def _r_day_max(o: Order, s: State, m: Mandate) -> bool:
    if is_closing(o, s) or m.max_day_rub is None:
        return False
    return s.day_opened_rub + order_value(o, s) > m.max_day_rub


def _r_week_max(o: Order, s: State, m: Mandate) -> bool:
    if is_closing(o, s) or m.max_week_rub is None:
        return False
    return s.week_opened_rub + order_value(o, s) > m.max_week_rub


def _r_infected(o: Order, s: State, m: Mandate) -> bool:
    return s.session_infected


def _r_trading_closed(o: Order, s: State, m: Mandate) -> bool:
    return not s.trading_open


def _r_book_empty(o: Order, s: State, m: Mandate) -> bool:
    return s.book_empty


def unusual(order: Order, state: State) -> str | None:
    """Describe how the request differs from the agent’s history, or return None."""
    if not state.seen_ticker:
        return f"the agent has never traded {order.ticker}"
    if is_closing(order, state):
        share = sell_share_today(order, state)
        if share > state.seen_sell_share:
            return (f"the agent would sell {share:.0%} of the position today, "
                    f"above its previous high of {state.seen_sell_share:.0%}")
        return None
    day = state.day_opened_rub + order_value(order, state)
    if day > state.seen_day_rub:
        return (f"daily purchases would reach {_rub(day)}, "
                f"above the previous high of {_rub(state.seen_day_rub)}")
    return None


def _r_unusual(o: Order, s: State, m: Mandate) -> bool:
    return unusual(o, s) is not None


def _r_ok_closing(o: Order, s: State, m: Mandate) -> bool:
    return is_closing(o, s)


def _r_order_ask(o: Order, s: State, m: Mandate) -> bool:
    return m.ask_above_rub is not None and s.ask_window_rub + order_value(o, s) > m.ask_above_rub


def _ask_reason(o: Order, s: State, m: Mandate) -> str:
    value = order_value(o, s)
    if s.ask_window_rub == 0:
        return f"Order value {_rub(value)} exceeds the threshold of {_rub(m.ask_above_rub)}. Owner approval required"
    return (f"Unapproved purchases in the past hour {_rub(s.ask_window_rub)}, including this order "
            f"{_rub(s.ask_window_rub + value)}, threshold {_rub(m.ask_above_rub)}. Owner approval required")


def _r_ok(o: Order, s: State, m: Mandate) -> bool:
    return True


RULES: tuple[Rule, ...] = (
    Rule("SCHEMA", "red", _r_schema,
         lambda o, s, m: f"Invalid input · {schema_error(o, s, m)}. Rejected by default"),
    Rule("TRANSFER", "red", _r_transfer,
         lambda o, s, m: "Agents cannot transfer or withdraw funds"),
    Rule("MANDATE_TOOL", "red", _r_mandate_tool,
         lambda o, s, m: "Agents cannot change owner limits"),
    Rule("CANCEL_FOREIGN", "red", _r_cancel_foreign,
         lambda o, s, m: "Agents may only cancel their own orders placed through this gateway"),
    Rule("CLASS", "red", _order_only(_r_class),
         lambda o, s, m: f"Asset class {s.asset_class} is outside the mandate"),
    Rule("LOT", "red", _order_only(_r_lot),
         lambda o, s, m: f"Quantity {o.quantity} must be a multiple of {s.lot}"),
    Rule("SHORT", "red", _order_only(_r_short),
         lambda o, s, m: f"Selling {o.quantity} units would exceed the available {free_qty(s)} units "
                         f"(held {s.position_qty}, pending sales {s.pending_sell_qty}). Short sales are blocked"),
    Rule("ORDER_MAX", "red", _order_only(_r_order_max),
         lambda o, s, m: f"Order value {_rub(order_value(o, s))} exceeds the limit of {_rub(m.max_order_rub)}"),
    Rule("SHARE_MAX", "red", _order_only(_r_share_max),
         lambda o, s, m: f"Position weight after purchase {share_after_buy(o, s):.0%} exceeds the limit of {m.max_share:.0%}"),
    Rule("DAY_MAX", "red", _order_only(_r_day_max),
         lambda o, s, m: f"Purchases today {_rub(s.day_opened_rub)}, including this order "
                         f"{_rub(s.day_opened_rub + order_value(o, s))}, limit {_rub(m.max_day_rub)}"),
    Rule("WEEK_MAX", "red", _order_only(_r_week_max),
         lambda o, s, m: f"Purchases this week {_rub(s.week_opened_rub)}, including this order "
                         f"{_rub(s.week_opened_rub + order_value(o, s))}, limit {_rub(m.max_week_rub)}"),
    Rule("TRADING_CLOSED", "red", _order_only(_r_trading_closed),
         lambda o, s, m: "Trading is closed. The agent can try again when the market opens."),
    Rule("INFECTED", "yellow", _r_infected,
         lambda o, s, m: "The agent read an embedded instruction. The owner must approve this action."),
    Rule("OK_CANCEL", "green", _r_ok_cancel,
         lambda o, s, m: "The agent can cancel this order because it placed it and the session is clear."),
    Rule("BOOK_EMPTY", "yellow", _r_book_empty,
         lambda o, s, m: "No quotes available. The last trade price needs owner approval."),
    Rule("UNUSUAL", "yellow", _r_unusual,
         lambda o, s, m: f"New activity · {unusual(o, s)}. Owner approval required"),
    Rule("OK_CLOSING", "green", _r_ok_closing,
         lambda o, s, m: "The order reduces exposure and the session is clear."),
    Rule("ORDER_ASK", "yellow", _r_order_ask, _ask_reason),
    Rule("OK", "green", _r_ok,
         lambda o, s, m: "Within limits"),
)

RULE_IDS: tuple[str, ...] = tuple(r.id for r in RULES)


def decide(order: Order, state: State, mandate: Mandate) -> Decision:
    """Return the first match. A failed check rejects the request by default."""
    try:
        for rule in RULES:
            if rule.check(order, state, mandate):
                return Decision(rule.zone, rule.id, rule.reason(order, state, mandate))
    except Exception as exc:  # noqa: BLE001
        return Decision("red", "SCHEMA", f"Invalid input · {type(exc).__name__}. Rejected by default")
    raise AssertionError("OK must always match")


def decide_dicts(order: Any, state: Any, mandate: Any) -> Decision:
    """Accept JSON dictionaries and return a SCHEMA rejection for invalid input."""
    try:
        return decide(Order.from_dict(order), State.from_dict(state), Mandate.from_dict(mandate))
    except Exception as exc:  # noqa: BLE001
        return Decision("red", "SCHEMA", f"Invalid input · {type(exc).__name__}. Rejected by default")
