# Project plan

The prototype started as a hackathon project in November 2026. The original schedule is in the [README](../README.md#project-history-and-terms). This page separates completed experiments from proposed work.

## Completed

- [x] Implement the ordered rules in Python and JavaScript. Check both versions against 209 shared cases.
- [x] Compare decisions with the session flag on and off for 30 synthetic instructions.
- [x] Generate four offline scenarios covering policy setup, history replay, a simulated trial and a flagged order.
- [x] Test an MCP proxy in a sandbox. The agent saw 68 tools. The proxy intercepted all five trading calls in that experiment.
- [x] Try a local model on five instructions and inspect the resulting limits.
- [x] Score 20 runs using the account state and tool log. Include four deliberately faulty controls and six lost responses.
- [x] Use USD throughout the offline examples and show historical sandbox outcomes as portfolio percentages.

## Planned integration

| Step | Evidence to collect |
| --- | --- |
| Draft a mandate using the Grok API | Compare five sample instructions against the local model experiment. Check whether vague instructions leave limits unset until the owner clarifies them. |
| Connect the engine to an MCP proxy | Inspect the broker log for any order the engine rejected. Check cancellation ownership and retry handling. |
| Check task completion | Run five scenarios with three simulated failures including a closed venue, a rejected order and a missing response after a fill. |
| Build the owner view | Show the reason, source event and exact proposal. Expire unanswered reviews after 15 minutes. |
| Run a trial before enabling trading | Compare proposed orders with account changes and report missed events, fees, rejected orders and review frequency. |
| Validate the report | Compare the scores with independent labels on 30 new cases. Aim for at least 27 agreements. Review all mismatches. |
| Test demand | Show the report to 8–10 agent users and ask what they would change before granting trading access. |

## How to verify this version

Run `make check` with Node.js available and confirm the JavaScript comparison ran. Run `make scenes` and inspect the generated summaries. The history replay should produce nine allowed purchases and three reviews. The trial should produce 19 allowed orders, 11 reviews and one rejection. One simulated order also fails to fill.

Open [the demo](https://spasster.github.io/agent-gateway/demo.html) and select the daily limit example. Confirm the extra dollar triggers a rejection. Compare the two AAPL sales and inspect the session flag. Then check the annotated [sandbox results](https://spasster.github.io/agent-gateway/#check).

Live accounts, automatic access to broker credentials, investment recommendations and performance forecasts are outside the current prototype.
