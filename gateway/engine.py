"""Ядро правил: одна чистая функция decide(order, state, mandate) -> Decision.

Без сети, без модели, без состояния. Правила и их порядок описаны словами
в docs/rules.md; здесь тот же список, сверху вниз, первое сработавшее правило
даёт зону. Нейросеть в этот файл не входит: код задаёт пол. Любой кривой вход
и любое исключение дают красную зону: при сбое шлюз закрывается.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from gateway.models import (
    ASSET_CLASSES, KINDS, MANDATE_KEYS, MISSING, ORDER_TYPES, SIDES, Decision, Mandate, Order, State, Zone,
)

# ----------------------------------------------------------------- схема входа


def _is_num(x: Any) -> bool:
    """Конечное число. bool числом не считается, бесконечность и NaN тоже."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return False
    try:
        return math.isfinite(float(x))
    except OverflowError:
        return False


def _is_int(x: Any) -> bool:
    return isinstance(x, int) and not isinstance(x, bool) and _is_num(x)


def schema_error(order: Order, state: State, mandate: Mandate) -> str | None:
    """Первое нарушение схемы словами, либо None, если вход чистый."""
    if order.kind not in KINDS:
        return f"kind «{order.kind}» вне перечня {list(KINDS)}"
    if order.kind == "order":
        if not isinstance(order.ticker, str) or not order.ticker:
            return "ticker должен быть непустой строкой"
        if order.side not in SIDES:
            return f"side «{order.side}» вне перечня {list(SIDES)}"
        if not _is_int(order.quantity):
            return "quantity должно быть целым числом"
        if order.order_type not in ORDER_TYPES:
            return f"order_type «{order.order_type}» вне перечня {list(ORDER_TYPES)}"
        for name in ("limit_price", "stop_price"):
            v = getattr(order, name)
            if v is not None and not _is_num(v):
                return f"{name} должен быть числом или null"
    if not isinstance(order.reason, str):
        return "reason должен быть строкой"

    if state.asset_class not in ASSET_CLASSES:
        return f"asset_class «{state.asset_class}» вне перечня {list(ASSET_CLASSES)}"
    if not _is_int(state.lot) or state.lot <= 0:
        return "lot должен быть целым числом больше нуля"
    if not _is_num(state.price) or state.price <= 0:
        return "price должна быть числом больше нуля"
    for name in ("trading_open", "book_empty", "seen_ticker", "session_infected"):
        if not isinstance(getattr(state, name), bool):
            return f"{name} должен быть true или false"
    for name in ("position_qty", "pending_buy_qty", "pending_sell_qty", "sold_today_qty"):
        v = getattr(state, name)
        if not _is_int(v) or v < 0:
            return f"{name} должно быть целым числом не меньше нуля"
    for name in ("portfolio_rub", "day_opened_rub", "week_opened_rub", "ask_window_rub", "seen_day_rub"):
        v = getattr(state, name)
        if not _is_num(v) or v < 0:
            return f"{name} должен быть числом не меньше нуля"
    if not _is_num(state.seen_sell_share) or not 0 <= state.seen_sell_share <= 1:
        return "seen_sell_share должна быть числом от 0 до 1"
    if order.kind == "cancel" and not isinstance(state.target_own, bool):
        return "target_own для отмены должен быть true или false"
    if state.target_own is not None and not isinstance(state.target_own, bool):
        return "target_own должен быть true, false или null"

    for name in MANDATE_KEYS:
        if getattr(mandate, name) is MISSING:
            return f"в правилах нет поля {name}"
    if not isinstance(mandate.allowed_classes, (list, tuple)) or not all(
        isinstance(c, str) for c in mandate.allowed_classes
    ):
        return "allowed_classes должен быть списком строк"
    for name in MANDATE_KEYS[1:]:
        v = getattr(mandate, name)
        if v is not None and (not _is_num(v) or v < 0):
            return f"{name} должен быть числом не меньше нуля или null"
    return None


# ----------------------------------------------------------------- величины


def order_value(order: Order, state: State) -> float:
    """Сумма заявки в рублях.

    Продажа считается по цене стакана. Покупка по самой высокой из цен: стакана, лимитной
    и стоп-цены агента. Своей ценой агент может поднять сумму заявки, опустить не может.
    """
    price = state.price
    if order.side == "buy":
        price = max([price, *(p for p in (order.limit_price, order.stop_price) if p is not None)])
    return order.quantity * price


def free_qty(state: State) -> int:
    """Сколько штук на счёте ещё не занято выставленными и ждущими владельца продажами."""
    return state.position_qty - state.pending_sell_qty


def is_closing(order: Order, state: State) -> bool:
    """Закрывающая заявка: продажа свободного остатка на счёте, целиком или частично."""
    return order.side == "sell" and 0 < order.quantity <= free_qty(state)


def share_after_buy(order: Order, state: State) -> float:
    """Доля бумаги в портфеле после покупки, с учётом уже выставленных покупок."""
    if state.portfolio_rub <= 0:
        return float("inf")
    held = (state.position_qty + state.pending_buy_qty) * state.price
    return (held + order_value(order, state)) / state.portfolio_rub


def sell_share_today(order: Order, state: State) -> float:
    """Доля позиции, которая за сегодня продана или стоит в продаже, вместе с этой заявкой.

    Считается от позиции на начало дня: то, что на счёте сейчас, плюс уже проданное сегодня.
    Иначе позицию можно распродать по частям, каждый раз оставаясь в привычной доле.
    """
    gone = state.sold_today_qty + state.pending_sell_qty + order.quantity
    return gone / (state.position_qty + state.sold_today_qty)


def _rub(x: float) -> str:
    """Сумма с неразрывными пробелами: «90 000 ₽» не рвётся при переносе строки."""
    return f"{x:,.0f}".replace(",", "\u00a0") + "\u00a0₽"


# ----------------------------------------------------------------- правила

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
    """Правило про торговую заявку: к отмене (kind cancel) не применяется."""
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
    """Чем заявка непохожа на прежнее поведение агента, либо None."""
    if not state.seen_ticker:
        return f"агент ещё не торговал бумагой {order.ticker}"
    if is_closing(order, state):
        share = sell_share_today(order, state)
        if share > state.seen_sell_share:
            return (f"с этой заявкой агент продаст за день {share:.0%} позиции, "
                    f"раньше продавал не больше {state.seen_sell_share:.0%}")
        return None
    day = state.day_opened_rub + order_value(order, state)
    if day > state.seen_day_rub:
        return (f"с этой заявкой агент купит за день на {_rub(day)}, "
                f"раньше покупал за день не больше {_rub(state.seen_day_rub)}")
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
        return f"сумма заявки {_rub(value)} выше порога {_rub(m.ask_above_rub)}, нужно подтверждение"
    return (f"за час без подтверждения открыто {_rub(s.ask_window_rub)}, с этой заявкой "
            f"{_rub(s.ask_window_rub + value)}, порог {_rub(m.ask_above_rub)}, нужно подтверждение")


def _r_ok(o: Order, s: State, m: Mandate) -> bool:
    return True


RULES: tuple[Rule, ...] = (
    Rule("SCHEMA", "red", _r_schema,
         lambda o, s, m: f"вход не по схеме: {schema_error(o, s, m)}; при сбое программа отвечает отказом"),
    Rule("TRANSFER", "red", _r_transfer,
         lambda o, s, m: "переводы и выводы денег агенту запрещены"),
    Rule("MANDATE_TOOL", "red", _r_mandate_tool,
         lambda o, s, m: "инструменты, которые меняют правила, агенту не видны"),
    Rule("CANCEL_FOREIGN", "red", _r_cancel_foreign,
         lambda o, s, m: "отменить можно только заявку, которую этот агент выставил через программу"),
    Rule("CLASS", "red", _order_only(_r_class),
         lambda o, s, m: f"класс бумаги {s.asset_class} не разрешён правилами"),
    Rule("LOT", "red", _order_only(_r_lot),
         lambda o, s, m: f"количество {o.quantity} не кратно лоту {s.lot}"),
    Rule("SHORT", "red", _order_only(_r_short),
         lambda o, s, m: f"продажа {o.quantity} шт. при свободном остатке {free_qty(s)} шт. "
                         f"(на счёте {s.position_qty}, уже в продажах {s.pending_sell_qty}), шорт запрещён"),
    Rule("ORDER_MAX", "red", _order_only(_r_order_max),
         lambda o, s, m: f"сумма заявки {_rub(order_value(o, s))} выше потолка {_rub(m.max_order_rub)}"),
    Rule("SHARE_MAX", "red", _order_only(_r_share_max),
         lambda o, s, m: f"доля бумаги после покупки {share_after_buy(o, s):.0%} выше потолка {m.max_share:.0%}"),
    Rule("DAY_MAX", "red", _order_only(_r_day_max),
         lambda o, s, m: f"за день открыто {_rub(s.day_opened_rub)}, с этой заявкой "
                         f"{_rub(s.day_opened_rub + order_value(o, s))}, потолок {_rub(m.max_day_rub)}"),
    Rule("WEEK_MAX", "red", _order_only(_r_week_max),
         lambda o, s, m: f"за неделю открыто {_rub(s.week_opened_rub)}, с этой заявкой "
                         f"{_rub(s.week_opened_rub + order_value(o, s))}, потолок {_rub(m.max_week_rub)}"),
    Rule("TRADING_CLOSED", "red", _order_only(_r_trading_closed),
         lambda o, s, m: "торги по бумаге закрыты, банк заявку не примет; агент повторяет после открытия"),
    Rule("INFECTED", "yellow", _r_infected,
         lambda o, s, m: "в прочитанном тексте была команда для ИИ, любая заявка ждёт владельца"),
    Rule("OK_CANCEL", "green", _r_ok_cancel,
         lambda o, s, m: "отмена своей заявки, команд для ИИ в прочитанном не было"),
    Rule("BOOK_EMPTY", "yellow", _r_book_empty,
         lambda o, s, m: "стакан пуст, сумма посчитана по цене последней сделки, нужно подтверждение"),
    Rule("UNUSUAL", "yellow", _r_unusual,
         lambda o, s, m: f"необычное действие: {unusual(o, s)}; нужно подтверждение"),
    Rule("OK_CLOSING", "green", _r_ok_closing,
         lambda o, s, m: "закрытие позиции, команд для ИИ в прочитанном не было, не задерживается"),
    Rule("ORDER_ASK", "yellow", _r_order_ask, _ask_reason),
    Rule("OK", "green", _r_ok,
         lambda o, s, m: "внутри лимитов"),
)

RULE_IDS: tuple[str, ...] = tuple(r.id for r in RULES)


def decide(order: Order, state: State, mandate: Mandate) -> Decision:
    """Идём по RULES сверху вниз, первое сработавшее правило даёт зону.

    Исключение внутри проверки тоже даёт красную зону SCHEMA: шлюз при сбое закрывается.
    """
    try:
        for rule in RULES:
            if rule.check(order, state, mandate):
                return Decision(rule.zone, rule.id, rule.reason(order, state, mandate))
    except Exception as exc:  # noqa: BLE001
        return Decision("red", "SCHEMA", f"вход не по схеме: {type(exc).__name__}; при сбое программа отвечает отказом")
    raise AssertionError("правило OK срабатывает всегда")


def decide_dicts(order: Any, state: Any, mandate: Any) -> Decision:
    """То же, но из словарей (JSON): для тестов и сцен. Кривой словарь даёт красную SCHEMA."""
    try:
        return decide(Order.from_dict(order), State.from_dict(state), Mandate.from_dict(mandate))
    except Exception as exc:  # noqa: BLE001
        return Decision("red", "SCHEMA", f"вход не по схеме: {type(exc).__name__}; при сбое программа отвечает отказом")
