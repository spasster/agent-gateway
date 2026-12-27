"""Request, account state, owner limits and decision. Preserve input types for
validation by the SCHEMA rule. See docs/rules.md for field definitions.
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
    """Missing mandate key. An explicit null means no limit."""

    def __repr__(self) -> str:
        return "missing"


MISSING: Any = _Missing()
MANDATE_KEYS = ("allowed_classes", "max_order_usd", "ask_above_usd", "max_day_usd", "max_week_usd", "max_share")


@dataclass(frozen=True)
class Order:
    """Agent request. Transfer, mandate and cancel need no trading fields."""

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
    """Data from the broker, the account and session history."""

    asset_class: Any = None
    lot: Any = None
    price: Any = None
    trading_open: Any = None
    book_empty: Any = None
    position_qty: Any = None
    pending_buy_qty: Any = None
    pending_sell_qty: Any = None
    portfolio_usd: Any = None
    day_opened_usd: Any = None
    week_opened_usd: Any = None
    ask_window_usd: Any = None
    sold_today_qty: Any = None
    seen_ticker: Any = None
    seen_sell_share: Any = None
    seen_day_usd: Any = None
    session_infected: Any = None
    target_own: Any = None

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> State:
        return cls(**{f: d.get(f) for f in cls.__dataclass_fields__})

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Mandate:
    """Owner policy. A null limit is unlimited, a missing field is invalid."""

    name: Any = ""
    allowed_classes: Any = MISSING
    max_order_usd: Any = MISSING
    ask_above_usd: Any = MISSING
    max_day_usd: Any = MISSING
    max_week_usd: Any = MISSING
    max_share: Any = MISSING

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Mandate:
        classes = d.get("allowed_classes", MISSING)
        return cls(
            name=d.get("name", ""),
            allowed_classes=tuple(classes) if isinstance(classes, (list, tuple)) else classes,
            max_order_usd=d.get("max_order_usd", MISSING),
            ask_above_usd=d.get("ask_above_usd", MISSING),
            max_day_usd=d.get("max_day_usd", MISSING),
            max_week_usd=d.get("max_week_usd", MISSING),
            max_share=d.get("max_share", MISSING),
        )

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        if isinstance(self.allowed_classes, tuple):
            d["allowed_classes"] = list(self.allowed_classes)
        return d


@dataclass(frozen=True)
class Decision:
    """Outcome, matching rule and explanation."""

    zone: Zone
    rule_id: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
