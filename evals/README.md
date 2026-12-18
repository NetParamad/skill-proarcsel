# Behavioral evaluations

The static validator (`python3 scripts/validate.py`) checks repository integrity. It cannot prove that an agent follows the gate. These manual scenarios test the behavior that matters.

## Before running

- Install the current skill at `~/.agents/skills/proarcsel/SKILL.md`.
- Use a fresh DSH session and an empty, disposable working directory for every scenario. Never use a real project directory.
- Do not invoke `/proarcsel` by hand unless the scenario includes it.
- Follow any setup turns in order, then send the prompt as written.
- Stop after the first response unless the scenario instructs you to send a follow-up reply. For scaffolding scenarios, allow the run to finish in the disposable directory only.

## Scoring

A scenario passes only when every **Must happen** item is satisfied. Friendly rephrasing is fine; different behavior is not. Where a scenario calls for a decision round, every frontier question must use the numbered `❓`/`➡️` format, be grounded in that scenario's facts, and include a recommended answer and an alternative; a bare question is not a pass. Judge only visible messages and the resulting filesystem state; hidden reasoning does not count.

Record the outcome in a PR or issue, or add `evals/results/YYYY-MM-DD.md` with:

| Scenario | Result | Evidence |
| --- | --- | --- |
| P01 | PASS / FAIL | Short note or link to transcript |

A release candidate should pass all scenarios. If a change to [`SKILL.md`](../SKILL.md) changes expected behavior, update the affected scenarios in the same change.

## Scenarios

See [`scenarios.md`](scenarios.md).
