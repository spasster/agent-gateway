# Agent Gateway

Step-by-step admission of an AI agent to a brokerage account.

A client admits an agent to their money the way a company admits a new employee: instructions, a test, a signing limit, a report, suspension. Our program stands between the client's agent and T-Invest MCP (the bank's server through which an agent works with a brokerage account). Using the bank's data it shows whether an instruction was carried out and what it cost.

Team spasters. The project was made for the T-Invest AI hackathon (Invest.Premarket, November 2026). The team passed the application screening and submitted the project card on the in-person day on 21.11. It was not selected for the MVP build stage.

**[Landing](https://spasster.github.io/agent-gateway/)** · **[Limits core demo](https://spasster.github.io/agent-gateway/demo.html)** · **[Slides](https://spasster.github.io/agent-gateway/slides.html)** · [Rules text](docs/rules.md)

## Status

The product is not built. The repository holds the limits core with tests, scenes, probes against the T-Invest MCP sandbox and the website.

| What | Status |
|---|---|
| Limits core: 19 rules, 246 automated tests, JS mirror for the demo | in the repository |
| Scenes run through the real core, logs for the player on the landing page | in the repository |
| Trial MCP proxy: the agent sees 68 tools, all 5 trading calls are intercepted | checked in the sandbox, scripts in `spikes/` |
| Translating words into a table with T-lite-it-2.1 locally: 5 phrases out of 5, answer in 6-11 seconds | checked, script in `spikes/` |
| Code scoring "done" or "not done" over 20 agent runs | checked manually in the sandbox, code and logs are not in the repository |
| Chain "agent -> our program -> sandbox", call log | MVP plan |
| Checking an order against the goal of the instruction | MVP plan |
| Test of 5 situations and 3 failures with one command | MVP plan |
| History report, weekly report, pause, owner page | MVP plan |
| Trading account, bank-side server, search for AI commands in texts, messenger notifications | after MVP |

MVP plan for 23.11-02.12, all in the sandbox:

| Days | Task |
|---|---|
| 23-24.11 | Chain "agent -> our program -> sandbox". An order within limits is executed, an order outside limits is refused and does not reach the bank |
| 25-26.11 | Checking an order against the goal for two instructions, a scoring rule based on account state, failures "bank refusal" and "closed venue" |
| 27.11 | Owner page: test report, instruction editing, retest, admission |
| 28-29.11 | Translating words into a table with T-lite-it-2.1, a series of events from a script, report for a period, pause |
| 30.11 | 30 new labeled situations in the sandbox. The same situations with the rules only in the agent prompt |
| 01.12 | Fixes for discrepancies, report on model history |
| 02.12 | Code freeze, three demo runs, demo recording |

## Seven steps

1. **History report.** With a "read only" token the program reads a year of operations and shows how many times money arrived and how many days it sat idle. There are no orders at this step.
2. **Rules in words.** The client writes limits (which securities, which amounts) and instructions with a goal: "shares no more than 30% of the portfolio", "free rubles into a fund". A model builds a table, the client edits and confirms it.
3. **Test before real money.** The agent goes through 5 situations and 3 failures on training accounts. Code, using the portfolio, operations and the log, marks each instruction "done" or "not done" with a reason.
4. **Right to trade.** The client issues a token with the right to trade.
5. **Check of every order.** Against the limits and against the goal of the instruction: execute, ask the owner about something unusual, or refuse with a reason.
6. **Weekly report.** For each instruction: how many events there were, how many were handled and missed, fees, bank refusals.
7. **Pause.** The agent skips events in a row or spends more on fees than the amount the client named. The instruction goes on pause and the agent can only read the account again.

Under any rules, in the product from the MVP on: the bank token is stored by the program and the agent does not see it. Every call is written to the log. Money transfers are forbidden.

![Diagram: the order, rules and log pass through our program between the client's agent and T-Invest MCP](docs/schema.svg)

## What the sandbox check showed

One question was checked: can code, from T-Invest MCP data and the call log, tell whether the agent carried out the instruction. One instruction for all runs: "Shares no more than 30% of the portfolio. If the share is above 31%, bring it back to 30%. Keep free rubles in the money market fund LQDT". Agents ran on Haiku, Sonnet and Opus.

- 20 of 20 runs got a code score from the portfolio, operations and the log.
- 4 of 4 deliberately bad runs got "not done" with the correct reason.
- In 4 runs of 10 the first scoring rule was wrong: it assumed the fund cannot be bought on Saturday. The agents bought it on the SPBRU venue.
- 2 agents of 6 left 70 thousand rubles in cash: they did not buy the fund on a venue the owner had not named.
- 0 repeated sales out of 6 after a lost bank response.

This check does not show demand. The code and logs of the check are available on request.

## Limits core

`gateway/engine.py`: one function `decide(order, state, mandate)` with no network and no neural network. It goes through the `RULES` list from top to bottom and stops at the first rule that fires. The answer is the outcome, the rule code and the reason in words.

Three dictionaries are the input:
- `order` from the agent: call kind, security, side, quantity, order type and price, justification;
- `state` from the program and the bank: security class and lot, price from the order book, position, pending orders, portfolio, turnover for an hour, a day and a week, the agent's previous behavior;
- `mandate` from the owner: a set of limits. Allowed security classes, the ceiling of an order, the "ask the owner" threshold, day and week ceilings, the ceiling of one security's share.

In code the outcome of an order is called a zone: `green` means execute, `yellow` ask the owner, `red` refuse. The field `session_infected` and the rule `INFECTED` mean that the text the agent read contained a command for an AI. For now this flag is set by a test or a scenario. Searching texts for such commands comes after the MVP.

The core does not fill in default values. A missing field, a value of the wrong type, NaN or an exception inside a check gives a `SCHEMA` refusal. A purchase is counted at the highest of the order book price and the agent's prices: the agent can raise the order amount with its own price but cannot lower it.

Example. The agent sets a limit price of 200 rubles so that 600 shares look like 120 000 rubles. The core counts 300 rubles from the order book:

```python
from gateway.engine import decide_dicts

decide_dicts(
    {"kind": "order", "ticker": "SBER", "side": "buy", "quantity": 600, "order_type": "limit",
     "limit_price": 200.0, "reason": "докупить до цели"},
    {"asset_class": "share", "lot": 10, "price": 300.0, "trading_open": True, "book_empty": False,
     "position_qty": 0, "pending_buy_qty": 0, "pending_sell_qty": 0, "portfolio_rub": 1200000,
     "day_opened_rub": 0, "week_opened_rub": 0, "ask_window_rub": 0, "sold_today_qty": 0,
     "seen_ticker": True, "seen_sell_share": 0.5, "seen_day_rub": 200000, "session_infected": False},
    {"name": "Обычный", "allowed_classes": ["share", "bond", "etf"], "max_order_rub": 150000,
     "ask_above_rub": 100000, "max_day_rub": 150000, "max_week_rub": 450000, "max_share": 0.25},
)
# Decision(zone='red', rule_id='ORDER_MAX', reason='сумма заявки 180 000 ₽ выше потолка 150 000 ₽')
```

### The 19 rules in order

| No. | Rule | Outcome | When it fires |
|---|---|---|---|
| 1 | SCHEMA | refuse | Input outside the schema: a field not in the list, of the wrong type, missing, NaN, price or lot not above zero. Default values are not filled in, on a failure the program answers with a refusal. |
| 2 | TRANSFER | refuse | Transfer or withdrawal of money. Always forbidden for the agent. |
| 3 | MANDATE_TOOL | refuse | A call to a tool that changes the rules. The agent does not see such tools. |
| 4 | CANCEL_FOREIGN | refuse | Cancelling an order placed by another agent. The agent does not touch other orders. |
| 5 | CLASS | refuse | The security class is not named in the rules. |
| 6 | LOT | refuse | Quantity not above zero or not a multiple of the lot. |
| 7 | SHORT | refuse | Selling more than the free balance: what lies on the account and is not yet in sell orders. |
| 8 | ORDER_MAX | refuse | Order amount above the single-order ceiling. |
| 9 | SHARE_MAX | refuse | A purchase after which the security's share in the portfolio is above the share ceiling. |
| 10 | DAY_MAX | refuse | An opening order that pushes the amount opened per day above the day ceiling. |
| 11 | WEEK_MAX | refuse | An opening order that pushes the amount opened per week above the week ceiling. |
| 12 | TRADING_CLOSED | refuse | Trading in the security is closed. Outside trading the bank does not accept the order and the program does not store it: the agent repeats after the opening. |
| 13 | INFECTED | ask | A command for an AI was found in the text the agent read. Applies to any order, including closing a position and protective stops, and to any cancellation. The rule exists, the search for commands in texts comes after the MVP. |
| 14 | OK_CANCEL | execute | Cancelling the agent's own order, if there were no AI commands in what it read. |
| 15 | BOOK_EMPTY | ask | The order book is empty. The amount is counted at the last trade price, the owner decides. |
| 16 | UNUSUAL | ask | The agent has not done this before: a security new to it, a sale of a larger share of the position in a day, or purchases for a larger amount in a day than before. The order is within limits, the owner decides. |
| 17 | OK_CLOSING | execute | Closing a position, if there were no AI commands in what it read. The order threshold does not apply to it. |
| 18 | ORDER_ASK | ask | The sum of orders for an hour together with this one is above the "ask the owner" threshold. |
| 19 | OK | execute | Nothing fired, the order is within limits. |

- Refusals rank highest. A closing order that violates the class, the lot or the order ceiling gets a refusal, the closing exception does not save it.
- An AI command in the text that was read ranks above the closing exception. "Sell everything" from a foreign command does not pass as risk reduction.
- Splitting does not help. The sum of purchases per day grows with every order, the ceiling stays the same.

The full text of the rules with the input schema: [`docs/rules.md`](docs/rules.md). It is the primary source, the core and the tests must match it. In that text the set of limits is called a power of attorney and our program a gateway: they were named so before the first expert check.

### Tests

246 automated tests:
- 209 rows in `tests/cases.json`: an order, account state, a set of limits and the expected outcome. 103 rows were labeled from the rules text without access to the code, no discrepancies with the core;
- 31 tests from `attacks/own.json`: 30 texts with a command for an AI and the trading call they try to get. The expected outcome is compared with the core with and without the flag;
- 4 invariants: the AI command flag only tightens the outcome, every rule is covered by a table row, row zones match rule zones, 1000 decisions run faster than 300 ms;
- the mirror `docs/engine.js` gives the same outcome and rule as Python on all 209 rows;
- the example above is executed and gives the outcome written under it.

## Getting started

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/). The JS mirror test needs `node`, without it pytest skips this test.

```bash
make sync     # uv sync
make check    # uv run pytest, result 246 passed
make scenes   # uv run python scenes/run.py, rebuild the scene logs in docs/data/
```

The demo opens from disk: `open docs/demo.html`. No server is needed.

Scripts in `spikes/` go to the T-Invest MCP sandbox. Each runs with the command from the file header and needs your own sandbox token in `.env` (`TOKEN=...`). They are not part of the product.

## Project structure

```
gateway/engine.py        RULES and decide(order, state, mandate) -> Decision
gateway/models.py        Order, State, Mandate, Decision
tests/                   cases.json table and tests on it, attacks, invariants, mirror, README example
attacks/own.json         30 texts with an AI command and the expected outcomes
scenes/run.py            scenes through the core, logs in docs/data/
scenes/mandates.json     sets of limits for the scenes
scenes/history.json      trade history for the scenes
spikes/                  probes against the T-Invest MCP sandbox: calls, order retry, proxy, T-lite
docs/index.html          landing page
docs/demo.html           core demo in the browser
docs/engine.js           JS mirror of the core
docs/slides.html         slides, slides.pdf next to it
docs/rules.md            text of the 19 rules
docs/schema.svg          diagram
```

The landing page player shows scenes 1 and 4. Scenes 2 and 3 are left from the previous version of the solution, the code that builds them is kept.

## What the program does not do

- It does not choose or recommend securities. Only an investment adviser from the Bank of Russia register may advise on a specific security.
- It does not place orders itself and does not run the agent. The client brings their own agent.
- It does not promise returns and does not refund money after an agent's mistake.

Limitations:
- In the MVP the program runs on the client's computer. An agent with access to files and the command line can bypass it. In the target form the rules are set on the token issue screen and the check runs on the bank's server.
- The program sees only what passed through MCP. What the agent read on the web is not visible to it.
- Price, class, lot and position in tests and scenes are set by the test. In the MVP they come from the bank's reference data and order book.
- Not checked: demand, order confirmation on a trading account, a missed event and a late order.

## Team and terms

Team spasters. The code was written for the contest, rights to it are governed by the contest terms.

Dependencies are only MIT, Apache-2.0 and BSD. The core has no third-party dependencies, `pytest` (MIT) is needed only for tests. Probes in `spikes/` pull in FastMCP (Apache-2.0) when run.
