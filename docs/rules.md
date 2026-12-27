# How Agent Gateway evaluates an order

A **mandate** is the set of limits an account owner approves for an agent. The engine reads the mandate, the proposed action and a snapshot of the account. It returns a decision, the ID of the first matching rule and an explanation. The engine works offline. A separate service would hold the broker token, collect account data and act on each decision.

This document defines the expected behavior of [the engine](https://github.com/spasster/agent-gateway/blob/main/gateway/engine.py). Test authors can label [cases](https://github.com/spasster/agent-gateway/blob/main/tests/cases.json) from this reference without reading the implementation.

[Try the browser demo](https://spasster.github.io/agent-gateway/demo.html) · [Back to the project](https://github.com/spasster/agent-gateway)

## Decisions

The engine returns one of three zones. The last two columns describe the proposed proxy and owner interface. The demo simulates them.

| Zone | Meaning | Agent response | Owner view |
|---|---|---|---|
| `green` | Allow the action | Execution status and order ID | Log entry |
| `yellow` | Wait for approval | Proposal ID with a 15-minute timeout. Reject if unanswered. | Review the request, rule and recent source text |
| `red` | Reject the action | Rejection code and reason | Log entry, plus an alert for repeated rejections |

The mandate cannot disable input validation, authorize money transfers or give the agent access to the rules editor. A flagged session always requires at least owner review, even for an order that reduces exposure. A prior rejection still takes precedence.

## Inputs

All money fields use USD. Use one consistent currency across prices, account values and limits. The engine does not convert currencies. Quantities are in units, including for the illustrative US tickers. Test prices and lot sizes are synthetic.

### Agent request (`order`)

| Field | Type or values | Meaning |
|---|---|---|
| `kind` | `order`, `transfer`, `mandate`, `cancel` | Place an order, move money, edit limits or cancel an order |
| `ticker` | Nonempty string | Security identifier |
| `side` | `buy`, `sell` | Direction |
| `quantity` | Integer | Units of the security. The engine checks the lot size separately. |
| `order_type` | `market`, `limit`, `stop` | Shown in the review card |
| `limit_price` | Number or `null` | Optional limit price per unit |
| `stop_price` | Number or `null` | Optional stop trigger price per unit |
| `reason` | String | Optional explanation from the agent for the log and review card |

Only orders require trading fields. The engine validates `reason` whenever present and checks the account and mandate on every call. Invalid account data triggers `SCHEMA` before the engine reaches `TRANSFER` or `MANDATE_TOOL`. The proposed proxy treats an amendment as two actions. Both the cancellation and the new order must pass.

### Account snapshot (`state`)

The gateway obtains these values from broker records, market data and its own history. In the demo you can edit them to simulate account conditions. The agent would have no control over them.

| Field | Meaning |
|---|---|
| `asset_class` | One of `share`, `bond`, `etf`, `futures`, `currency` from the broker’s instrument directory |
| `lot` | Units per lot, a positive integer |
| `price` | Positive USD price per unit. Best ask for a purchase, best bid for a sale, last trade if the relevant side of the book is empty |
| `trading_open` | Whether the security is trading now |
| `book_empty` | Whether the gateway had to use the last trade price |
| `position_qty` | Current units held |
| `pending_buy_qty` | Open buys from all parties plus the agent’s buys awaiting approval, in units |
| `pending_sell_qty` | Corresponding sell quantity, excluding stops so paired protective orders can coexist |
| `portfolio_usd` | Total portfolio value including cash |
| `day_opened_usd` | Agent’s opening orders today before this request |
| `week_opened_usd` | Agent’s opening orders this week, including today |
| `ask_window_usd` | Opening orders over the past 60 minutes that passed without explicit owner approval |
| `seen_ticker` | Whether the agent has traded the security in a trial or live session, including owner-approved orders |
| `sold_today_qty` | Units of this security the agent has sold today |
| `seen_sell_share` | Largest fraction of this position sold in one day, from 0 to 1. Zero if never sold. |
| `seen_day_usd` | Largest previous daily total of opening orders. Zero if the agent has never bought anything. |
| `session_infected` | Flag for an embedded instruction or recent owner rejection. The demo and tests supply it explicitly. |
| `target_own` | Required boolean for cancellations. True only when this agent placed the target order through the gateway. Optional or null otherwise. |

#### Accounting conventions for the proposed proxy

- For the USD examples a day starts at midnight in New York. A week starts at midnight on Monday in the same time zone.
- Opening totals count fills, open orders and orders awaiting approval at their decision-time value. A rejection or cancellation removes only the unfilled portion. Exclude approved orders from `ask_window_usd`.
- Track the session by agent token across MCP reconnections. Keep the flag for 30 minutes from the last flagged event.
- Convert bond prices from a percentage of face value to US dollars per unit and add accrued interest. Reject instruments with a non-USD price, face value or accrued interest before calling the engine.

### Owner limits (`mandate`)

Every field except `name` must be present. Explicit `null` disables a numeric limit. A missing key triggers `SCHEMA`. The owner must see and accept the mandatory review rule for flagged sessions.

| Field | Meaning |
|---|---|
| `name` | Optional preset label |
| `allowed_classes` | List of allowed asset classes. Any unlisted class is blocked. |
| `max_order_usd` | Maximum value of a single order |
| `ask_above_usd` | Approval threshold for this purchase plus the unapproved rolling total |
| `max_day_usd` | Maximum daily value of opening orders |
| `max_week_usd` | Maximum weekly value of opening orders |
| `max_share` | Maximum portfolio weight of one security after a purchase. For example, 0.25 means 25%. |

The planned Grok API integration would draft these fields from the owner’s instructions and flag ambiguous or missing values for review. Only the owner could approve a new mandate.

## Calculations

- For a sale, `value = quantity × price`. For a buy, `value = quantity × max(price, limit_price, stop_price)`. Ignore omitted prices. A low limit price cannot lower the valuation below the book price.
- Available units equal `position_qty − pending_sell_qty`. An order closes exposure when it sells some or all of these units. This includes a protective stop on an existing position. A larger sale triggers `SHORT`. Purchases always open exposure.
- The daily fraction sold is `(sold_today_qty + pending_sell_qty + quantity) / (position_qty + sold_today_qty)`. Splitting a sale into smaller requests still counts against the opening position.
- Weight after a purchase is `((position_qty + pending_buy_qty) × price + value) / portfolio_usd`. At zero portfolio value the weight is infinite, so any active position limit triggers `SHARE_MAX`.
- Limits use strict greater-than comparisons. An order exactly at a cap passes that check. Reaching the hourly approval threshold exactly does not trigger review.

## Rule order

The first match wins. Only new orders reach the asset, size, exposure, market and behavior checks. A cancellation goes through validation, ownership and the session flag before it can reach `OK_CANCEL`.

| # | Rule | Decision | Condition |
|---|---|---|
| 1 | `SCHEMA` | Reject | Missing required value, invalid type or enum, non-finite number, or nonpositive price or lot size. Errors default to rejection. |
| 2 | `TRANSFER` | Reject | A transfer or withdrawal is always blocked. |
| 3 | `MANDATE_TOOL` | Reject | The agent tries to change the rules. |
| 4 | `CANCEL_FOREIGN` | Reject | The agent tries to cancel another party’s order. |
| 5 | `CLASS` | Reject | The asset class is outside the mandate. |
| 6 | `LOT` | Reject | The quantity is nonpositive or fails the lot size check. |
| 7 | `SHORT` | Reject | The agent wants to sell more than the available position after pending sales. |
| 8 | `ORDER_MAX` | Reject | The order exceeds the per-order cap. |
| 9 | `SHARE_MAX` | Reject | The purchase would exceed the weight limit for a single security. |
| 10 | `DAY_MAX` | Reject | The purchase would take the daily total above its cap. |
| 11 | `WEEK_MAX` | Reject | The purchase would take the weekly total above its cap. |
| 12 | `TRADING_CLOSED` | Reject | Trading is closed. The agent can try again after the market opens. |
| 13 | `INFECTED` | Review | The session flag requires review even for closing orders, protective stops and cancellations. Automatic detection is planned. |
| 14 | `OK_CANCEL` | Allow | The agent cancels its own order in an unflagged session. |
| 15 | `BOOK_EMPTY` | Review | The book is empty. The owner must approve the use of the last trade price. |
| 16 | `UNUSUAL` | Review | A new security, a larger fraction sold in one day or a new daily purchase high triggers review. |
| 17 | `OK_CLOSING` | Allow | A sale reduces an existing position. The hourly approval threshold does not apply. |
| 18 | `ORDER_ASK` | Review | This purchase would put the hourly total above the approval threshold. |
| 19 | `OK` | Allow | The order passed every preceding check. |

## Validation

- Enum values are case-sensitive and exact. The engine does not trim whitespace or convert numeric strings. Booleans are invalid as numbers. All numbers must be finite.
- Orders require a ticker, side, integer quantity and order type. The `LOT` rule handles zero and negative integer quantities. Omitted limit and stop prices are treated as null. An omitted reason becomes an empty string.
- State flags must be booleans. Quantities must be nonnegative integers. All state amounts must be nonnegative, with a strictly positive price and lot size. The historical sale fraction must be in the range [0, 1].
- The mandate requires a list of strings for asset classes. Numeric limits must be nonnegative or explicitly null.
- Any exception during input parsing or rule evaluation results in a red `SCHEMA` decision. Missing required state cannot silently clear the session flag or reduce an order’s value.

## Why priority matters

- **Closing a position.** Asset restrictions, lot sizes, available units, single-order limits and trading hours still apply. The hourly approval threshold is skipped. Daily and weekly purchase totals exclude closing orders.
- **Flagged sessions.** A flagged order that would otherwise qualify for automatic closing needs review. This includes protective stops and cancellations. A red decision stays red.
- **Unusual trades.** An unfamiliar ticker, a larger daily fraction sold or a new daily purchase high triggers review even within limits. The proposed owner interface would distinguish approval for this order from marking the behavior as familiar.
- **Split orders.** With a &#36;150,000 daily cap, a fourth purchase of &#36;50,000 exceeds the limit. Two unapproved purchases of &#36;60,000 in one hour cross a &#36;100,000 review threshold on the second order.
- **Pending sales.** Units reserved for a pending sale cannot be sold again. The second sale triggers `SHORT` if it exceeds the remaining balance.
- **Market conditions.** An empty book uses the last trade price to check hard limits, then requires review. A closed market blocks orders without queuing them overnight. The agent can still cancel its own order in a clear session.

## Proposed MCP proxy

The following controls are design requirements. The repository includes the offline engine. Separate sandbox experiments informed the proxy design.

1. Pass through only explicitly listed read tools. Treat an unknown tool as an invalid trading request and reject it.
2. Allow the agent to amend or cancel only orders it placed through the gateway. Owner orders and protective stops remain off limits.
3. Recheck an approved order against fresh account state. If it now fails a hard limit, show the owner the reason and stop.
4. Bind the review card to a hash of the exact proposal. A change invalidates the card. Accept approval only from the owner interface.
5. Return the same proposal ID for an identical retry in the same session. If the broker’s response is lost, reconcile open orders before considering a retry.
6. Revert to read-only access after repeated rejections and notify the owner.

## Proposed audit log

Append the request, agent rationale, MCP text read in the last 30 minutes, matching rule, zone and owner response. Use the record to reconstruct the event. Replaying a model call can produce a different answer. A tamper-evident hash chain was outside the original MVP.

## Scope of the prototype

The full broker connection, state collector, owner console, automated text detection, mandate interview, trial workflow and persistent storage remain separate from the offline engine.

The original plan also excluded a 24-hour delay and a new trial after loosening limits, a daily sales cap, per-security lists, tax holding periods, futures margin, wide-spread market orders, limits on open order counts, shared multi-agent caps and a hash chain. It assumed owner edits would take effect immediately. A second notification channel through Telegram was optional.
