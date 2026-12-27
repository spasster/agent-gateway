# Design decisions

[Prototype specification](spec.md) · [Rule reference](rules.md) · [Project plan](plan.md)

## Separate proposed actions from execution

The Python engine takes three inputs and returns a decision. A broker adapter would supply account state and own the trading token. Keeping those roles separate lets the same fixtures run locally and in a browser. The browser has no trading connection.

A local process cannot prevent a separate agent with filesystem or shell privileges from reaching credentials outside the process. A production deployment would need enforcement at the broker or another isolated boundary.

## Evaluate hard limits first

Malformed requests fail validation. A missing limit cannot silently turn into an unlimited mandate. A prohibited asset, withdrawal or order above a hard cap remains blocked even when a session has been flagged. The session flag can only tighten decisions. It can require review of a sale that normally qualifies for the closing exemption.

The engine uses the book price or a higher proposed purchase price to calculate exposure. It counts pending purchases toward position weight and reserved sales against available holdings. Daily and weekly totals prevent splitting a purchase across smaller orders. A rolling hour determines which purchases require explicit owner approval.

## Keep a record of what happened

Two identical order requests produced two fills in a sandbox experiment. A timeout does not establish that an order failed. The proposed proxy must reconcile broker records before it considers a retry. The owner would see a single proposal ID for repeated requests.

The agent's explanation cannot establish whether the task succeeded. The evaluation uses positions, transactions and tool calls. The initial scoring rule assumed a fund could not trade on a particular day. Another venue filled the order. The first scoring pass misclassified four of ten runs, so the results table uses the corrected scores.

## Distinguish the demo from the study

US tickers and USD prices belong to fictional scenarios. The separate brokerage experiment ran on one day and used a single task. The [results table](https://spasster.github.io/agent-gateway/#check) gives final cash as a percentage of the total portfolio. Values below one hundredth of a percent are shown as less than 0.01%. The call trace uses elapsed time.

Two of six runs with a lost response left about 70% in cash. The task omitted the alternative venue. No agent repeated the sale in those six runs. These observations motivate further testing. They do not establish failure rates for other tasks.

## Keep model output advisory

The local model experiment converted five instructions into candidate limits. The interview in the demo is scripted. A planned model integration would ask about missing values and present a draft for the owner to approve. The deterministic engine remains responsible for each order decision.

The session flag is also a supplied input. The tests compare the same request with the flag on and off. They measure rule behavior without estimating the accuracy of a text detector.
