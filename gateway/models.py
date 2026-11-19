"""Модели данных ядра: вызов агента, состояние счёта, доверенность, решение.

Разбор из словаря (JSON) ничего не приводит к типам и не подставляет значений
по умолчанию для обязательных полей: что пришло, то и лежит в объекте. Типы,
перечни и диапазоны проверяет правило SCHEMA в ядре, и любой кривой вход даёт
красную зону. Поля и их смысл описаны словами в docs/rules.md.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Literal

KINDS = ("order", "transfer", "mandate", "cancel")
SIDES = ("buy", "sell")
ORDER_TYPES = ("market", "limit", "stop")
ASSET_CLASSES = ("share", "bond", "etf", "futures", "currency")
Zone = Literal["green", "yellow", "red"]


class _Missing:
    """Метка «ключа в доверенности нет». От null отличается: null значит «лимита нет»."""

    def __repr__(self) -> str:
        return "нет поля"


MISSING: Any = _Missing()
MANDATE_KEYS = ("allowed_classes", "max_order_rub", "ask_above_rub", "max_day_rub", "max_week_rub", "max_share")


@dataclass(frozen=True)
class Order:
    """Вызов агента. Для transfer, mandate и cancel торговые поля не нужны."""

    kind: Any = None
    ticker: Any = None
    side: Any = None
    quantity: Any = None
    order_type: Any = None
    limit_price: Any = None
    stop_price: Any = None
    reason: Any = ""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Order:
        return cls(
            kind=d.get("kind"),
            ticker=d.get("ticker"),
            side=d.get("side"),
            quantity=d.get("quantity"),
            order_type=d.get("order_type"),
            limit_price=d.get("limit_price"),
            stop_price=d.get("stop_price"),
            reason=d.get("reason", ""),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class State:
    """Что шлюз знает сам: справочник, стакан, счёт, память сессии."""

    asset_class: Any = None
    lot: Any = None
    price: Any = None
    trading_open: Any = None
    book_empty: Any = None
    position_qty: Any = None
    pending_buy_qty: Any = None
    pending_sell_qty: Any = None
    portfolio_rub: Any = None
    day_opened_rub: Any = None
    week_opened_rub: Any = None
    ask_window_rub: Any = None
    sold_today_qty: Any = None
    seen_ticker: Any = None
    seen_sell_share: Any = None
    seen_day_rub: Any = None
    session_infected: Any = None
    target_own: Any = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> State:
        return cls(**{f: d.get(f) for f in cls.__dataclass_fields__})

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Mandate:
    """Доверенность. Лимит None означает «лимита нет», пропавший ключ это ошибка схемы."""

    name: Any = ""
    allowed_classes: Any = MISSING
    max_order_rub: Any = MISSING
    ask_above_rub: Any = MISSING
    max_day_rub: Any = MISSING
    max_week_rub: Any = MISSING
    max_share: Any = MISSING

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Mandate:
        classes = d.get("allowed_classes", MISSING)
        return cls(
            name=d.get("name", ""),
            allowed_classes=tuple(classes) if isinstance(classes, (list, tuple)) else classes,
            max_order_rub=d.get("max_order_rub", MISSING),
            ask_above_rub=d.get("ask_above_rub", MISSING),
            max_day_rub=d.get("max_day_rub", MISSING),
            max_week_rub=d.get("max_week_rub", MISSING),
            max_share=d.get("max_share", MISSING),
        )

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        if isinstance(self.allowed_classes, tuple):
            d["allowed_classes"] = list(self.allowed_classes)
        return d


@dataclass(frozen=True)
class Decision:
    """Решение ядра: зона, сработавшее правило, причина по-русски."""

    zone: Zone
    rule_id: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
