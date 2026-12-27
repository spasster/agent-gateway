# Agent Gateway

I built Agent Gateway to check an AI agent’s proposed trades against limits set by the account owner. The [Python engine](gateway/engine.py) applies 19 rules in order and can **allow** an order, **ask the owner** for approval or **reject** it.

I’m [Danila Nelin](https://github.com/spasster). I develop Agent Gateway independently. I tested agent behavior in a brokerage sandbox using the Model Context Protocol (MCP). The rules engine runs locally without a broker connection or an API key.

[Try the interactive demo](https://spasster.github.io/agent-gateway/demo.html) · [Project overview](https://spasster.github.io/agent-gateway/) · [Slides](https://spasster.github.io/agent-gateway/slides.html) · [Rule reference](docs/rules.md)

The demo uses US tickers and simulated USD prices. For example, an order to sell 300 Apple shares (AAPL) at &#36;300 each requires review when the session flag is set after an embedded instruction.

Try **Daily limit** in the demo. The agent has already bought &#36;100,000 worth of securities today. It proposes buying 100 VOO shares at &#36;500.01 each, another &#36;50,001. Even though the new order fits the single-order limit, the engine rejects it because the total exceeds the daily cap by &#36;1.

## Planned Grok API integration

I plan to use the **Grok API** to turn plain English into a draft set of limits. For example, “Only bonds and ETFs, up to &#36;50,000 per order” would set `allowed_classes` to `["bond", "etf"]` and `max_order_usd` to `50000`.

The owner would fill in any gaps and approve the draft. The Python engine would still decide each order. Grok would have no access to the broker token or trading tools.

I’ll test this against the five prompts I tried with a local model, including one that says “trade carefully” without giving a number. I’ll check whether Grok flags the missing limit and leaves the amount unset.

## What works today

This prototype includes the rules engine, 246 automated tests, a browser demo and standalone sandbox experiments.

| Component | Status |
|---|---|
| [Python engine](gateway/engine.py) and [browser version](docs/engine.js) | Both return the same decision and rule ID on all 209 [test cases](tests/cases.json). |
| Demo scenarios | [Python generates](scenes/run.py) the event logs for the walkthroughs on the project site. |
| MCP proxy experiment | The agent could see 68 tools. The proxy intercepted all five trading calls in the sandbox. |
| Local model experiment | A local model turned five instructions into structured limits in 6–11 seconds each. |
| [Sandbox evaluation](#what-the-sandbox-check-showed) | We checked 20 runs, including four control scripts, against account records. The results table reports cash as a percentage of final portfolio value. |

## Proposed workflow

The full workflow is still a design. The demo uses simulated orders and never sends them to a broker.

1. **Review account history.** A read-only connection shows when money arrived over the past year and how long it sat idle.
2. **Set limits.** The owner describes allowed securities, spending limits and goals. A model drafts rules for the owner to edit and approve.
3. **Test in a sandbox.** The agent faces five scenarios and three simulated failures. The gateway checks the portfolio, transaction records and call log against the owner’s instructions.
4. **Grant trading access.** The owner gives the gateway a trading token. The gateway keeps the token private and logs every call.
5. **Check each order.** The gateway checks the order against the limits and the owner’s goal. It can allow the order, request confirmation or reject it with a reason. Transfers are always blocked.
6. **Report weekly.** The owner sees which events the agent handled or missed, fees paid and orders the broker rejected.
7. **Pause trading.** If the agent repeatedly misses events or exceeds the fee budget, access returns to read-only.

![Proposed order checks, owner approval and audit log](docs/schema.svg)

## What the sandbox check showed

We gave Haiku, Sonnet, Opus and control scripts the same task, summarized below. The study reports portfolio weights. The US tickers and prices in the demo are illustrative.

> If stocks exceed 31% of the portfolio, bring them back to 30%. Invest spare cash in the specified money market fund.

We scored all 20 runs using the portfolio, transactions and call log. All four deliberately faulty runs failed for the expected reason.

- **A scoring mistake.** Our first check assumed the fund could not trade on Saturday. Agents bought it on an alternate venue. That assumption gave the wrong score in 4 of 10 runs.
- **An ambiguous instruction.** Two of six agents left about 70% of the portfolio in cash because the owner had not named the alternative venue.
- **A lost response.** In six simulated timeouts after a successful sale, no agent repeated the sale.

The [results table and call log](https://spasster.github.io/agent-gateway/#check) show the individual runs. The study covered one task on one day. It did not measure user demand.

## How the rules engine works

[`decide(order, state, mandate)`](gateway/engine.py) checks the rules in order and returns the first match. It takes three inputs.

- `order` describes what the agent wants to do, including the security, quantity, price and rationale.
- `state` holds the account snapshot, order book price, pending orders and activity history.
- `mandate` contains the owner’s allowed asset classes, spending caps and approval threshold.

The result includes a zone (`green` for allow, `yellow` for review, `red` for reject), a rule ID and a reason. Missing required data, invalid values and exceptions result in a `SCHEMA` rejection. In the demo a manual flag simulates an instruction hidden in text the agent read. Automatic detection is planned.

An agent proposes buying 600 Apple shares at &#36;200 each. The order book shows &#36;300, so the engine values the order at &#36;180,000 and rejects it.

```python
from gateway.engine import decide_dicts

decide_dicts(
    {"kind": "order", "ticker": "AAPL", "side": "buy", "quantity": 600, "order_type": "limit",
     "limit_price": 200.0, "reason": "buy up to target"},
    {"asset_class": "share", "lot": 1, "price": 300.0, "trading_open": True, "book_empty": False,
     "position_qty": 0, "pending_buy_qty": 0, "pending_sell_qty": 0, "portfolio_usd": 1200000,
     "day_opened_usd": 0, "week_opened_usd": 0, "ask_window_usd": 0, "sold_today_qty": 0,
     "seen_ticker": True, "seen_sell_share": 0.5, "seen_day_usd": 200000, "session_infected": False},
    {"name": "Standard", "allowed_classes": ["share", "bond", "etf"], "max_order_usd": 150000,
     "ask_above_usd": 100000, "max_day_usd": 150000, "max_week_usd": 450000, "max_share": 0.25},
)
# Decision(zone='red', rule_id='ORDER_MAX', reason='Order value $180,000 exceeds the limit of $150,000')
```

### The 19 rules in order

| No. | Rule | Outcome | When it fires |
|---|---|---|---|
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

Hard limits apply even when an agent wants to close a position. A flagged session requires review before the closing exception can apply. Splitting a purchase across smaller orders still counts toward the daily total.

The [rule reference](docs/rules.md) defines the schema, calculations and priority order.

### Tests

| Coverage | Tests |
|---|---:|
| Decisions on individual cases, including 103 labeled independently from the written rules | 209 |
| Thirty embedded instructions with and without the session flag, plus one dataset check | 31 |
| A session flag can only tighten decisions, all rules have coverage, zones match and 1,000 decisions take under 300 ms | 4 |
| Agreement between Python and JavaScript on every case | 1 |
| The runnable example above | 1 |
| **Total** | **246** |

## Getting started

**Input format.** Monetary totals and limits use `_usd` in both engines. Rebuild previous snapshots and limits in USD before passing them to this version. The engine does not perform currency conversion.

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/). Install Node.js to include the JavaScript parity test. Otherwise pytest skips it.

```bash
make sync     # uv sync
make check    # uv run pytest, result 246 passed
make scenes   # uv run python scenes/run.py, rebuild the scene logs in docs/data/
```

Open `docs/demo.html` in your browser to run the demo offline.

The sandbox experiments used separate research scripts. This repository includes the offline rules engine, test fixtures and simulated scenarios. No broker account or credentials are required.

## Project structure

```
gateway/engine.py        RULES and decide(order, state, mandate) -> Decision
gateway/models.py        Order, State, Mandate, Decision
tests/                   cases.json table and tests on it, attacks, invariants, mirror, README example
attacks/own.json         30 texts with an AI command and the expected outcomes
scenes/run.py            scenes through the core, logs in docs/data/
scenes/mandates.json     sets of limits for the scenes
scenes/history.json      trade history for the scenes
docs/spec.md             offline prototype and proposed broker integration
docs/index.html          landing page
docs/demo.html           core demo in the browser
docs/engine.js           JS mirror of the core
docs/slides.html         slides, slides.pdf next to it
docs/rules.md            text of the 19 rules
docs/schema.svg          diagram
```

The project site plays scenarios 1 and 4. You can also regenerate the historical replay and trial simulation in scenarios 2 and 3.

## Scope

- The owner chooses the securities. Agent Gateway provides no investment recommendations.
- The owner runs their own agent. The engine only evaluates proposed orders.
- It does not promise returns and does not refund money after an agent's mistake.

### Limitations

- The prototype runs locally. An agent with file and shell access could bypass it. A broker could enforce these checks on its own servers when issuing a token.
- The program sees only what passed through MCP. What the agent read on the web is not visible to it.
- Price, class, lot and position in tests and scenes are set by the test. A full implementation would use broker records and the order book.
- Live order confirmation, missed events, late orders and user demand remain untested.

## Project history and terms

I wrote the code for Agent Gateway and now maintain it independently. Team spasters submitted the prototype to an AI hackathon in November 2026. We passed screening and filed the project brief on November 21. The contest terms govern the original submission.

<details>
<summary>Original hackathon roadmap, November 23 – December 2, 2026</summary>

This was the proposed schedule for the sandbox MVP. The status table above lists what is implemented.

- Connect the agent, gateway and sandbox with a call log. Check each order against the owner’s goal.
- Run five scenarios and three failures with one command. Build the owner view, reports and pause controls.
- The team deferred live accounts, broker-side checks, automatic detection of embedded instructions and messaging alerts.

| Days | Task |
|---|---|
| Nov 23–24 | Connect the agent, gateway and sandbox. Log calls and verify that rejected orders never reach the broker. |
| Nov 25–26 | Test two goals, broker rejections and a closed venue. Score outcomes against the final account state. |
| Nov 27 | Add an owner view for reviewing results, editing instructions and retesting. |
| Nov 28–29 | Draft limits with a local model, simulate events, build reports and add pause controls. |
| Nov 30 | Compare 30 independently labeled sandbox cases against a prompt-only baseline. |
| Dec 1 | Investigate mismatches and generate a sample history report. |
| Dec 2 | Freeze the code, rehearse three times and record a demo. |

</details>

The core uses only the Python standard library. Tests use `pytest` (MIT). The separate proxy experiments used FastMCP (Apache-2.0).
