# Agent Gateway prototype

An account owner sets limits on an agent's orders. The engine checks each request against those limits and a snapshot of the account. It returns a decision, the first matching rule and a reason. The demo runs offline with fictional orders. The engine never holds credentials or sends an order.

[Run the demo](https://spasster.github.io/agent-gateway/demo.html) · [Rule reference](rules.md) · [Design decisions](decisions.md) · [Project plan](plan.md)

## Available today

| Component | Input | Result |
| --- | --- | --- |
| Python engine | Order, account snapshot, owner mandate | Decision and explanation from 19 ordered rules |
| Browser demo | Editable form or JSON | Decision, rule trace and comparison with the session flag toggled |
| Scenario generator | Simulated history, sample limits and scripted actions | Four JSON files and one offline JavaScript bundle |
| Test suite | 209 labeled decisions, 30 embedded instructions, invariants and a README example | Python checks and agreement with JavaScript on zones and rule IDs |

The [rule reference](rules.md) defines the schema, all 19 rules in evaluation order, validation behavior and accounting conventions. The [README](../README.md) contains a runnable Python example.

## USD fixtures

The simulated portfolio uses Apple (AAPL), Booking Holdings (BKNG), Exxon Mobil (XOM), VOO and SGOV. UST-10Y represents a generic Treasury note. All prices, lots, cash amounts and headlines are synthetic. The fixtures do not identify securities to a live broker.

Account totals and monetary caps use the suffix `_usd`. Prices are per unit in the same currency. An upstream adapter must supply consistent amounts. No exchange rate is applied. Explicit null caps disable the corresponding limits. Missing required fields fail validation.

For example, the owner has already purchased &#36;100,000 of securities today. A request to buy 100 VOO shares at &#36;500.01 adds &#36;50,001. It would take the total to &#36;150,001. The &#36;150,000 daily cap triggers `DAY_MAX`.

## Proposed broker connection

1. The owner defines the task and approves the limits. A model can draft a policy. The owner decides which values to accept. Only the owner may edit the mandate.
2. An MCP proxy holds the broker token and exposes a restricted tool set. The agent submits a proposed order and its rationale. The proxy collects prices, positions, pending trades, session history and trading status from trusted records.
3. The engine evaluates the action. A rejection stops here. A review produces a proposal ID valid for 15 minutes. A timeout counts as a rejection. Approval covers only the exact proposed order.
4. Before forwarding an approved order, the proxy refreshes the account and checks hard limits again. It reconciles missing broker responses against transaction records before retrying.
5. The proxy records the decision, matching rule and broker response. Separate evaluation compares the final positions and fees against the task. Repeated failures or a fee overrun can return the account to read-only access.

The broker connection, persistent log, owner interface, automatic detection of embedded instructions and goal checks remain design work. The sample review card and interview are scripted.

## Evaluation

The [sandbox study](https://spasster.github.io/agent-gateway/#check) tested scoring on 20 runs of one task. It used account records from a separate brokerage sandbox. The site reports allocation percentages to keep those observations separate from the US examples. A replay of the four local scenarios does not rerun this study.

For a new study, record the task, permitted venues, starting weights, target range and evaluation rules before the first run. Separate a rejected request from a lost response after a fill. Report both missed tasks and unintended actions.
