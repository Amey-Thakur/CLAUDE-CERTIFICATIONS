# Claude Certified Developer – Professional cheat sheet

One page for the day before. The full treatment is in [README.md](README.md); the authority is the [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF").

[![Claude Certified Developer – Professional cheat sheet: exam code, item count, time, pass mark, fee, domain weights, and nine rules](../.github/assets/cheat-sheet-developer-professional.png "The Developer Professional cheat sheet, one printable page")](../.github/assets/cheat-sheet-developer-professional.png "View the cheat sheet at full size")

## The facts

| | |
| --- | --- |
| Code | CCDV-P |
| Items | 70, of which 60 are scored and 10 are unscored |
| Time | 120 minutes |
| Pass | 720 on 100 to 1,000 |
| Fee | 175 USD before partner discount |
| Valid | 12 months, free open-book renewal |
| Language | English and Japanese |

## Where the marks are

```text
Integration, reliability, grounding  ████████████████████  20%
Agent architecture and orchestration █████████████████     17%
Observability and monitoring         ████████████          12%
Evaluation engineering               ████████████          12%
Runtime guardrails and security      ███████████           11%
Debugging and incident response      ██████████            10%
Agent fleet operations               ██████████            10%
Cost and latency at scale            ████████               8%
```

Domains 1 and 2 are 37% between them. Everything else is in single or low double digits, so the exam rewards operational breadth rather than one deep speciality.

## Nine rules

1. **Tell a rate limit, a safety refusal and a context-window stop apart before you retry.** They look alike at the call site and want opposite responses.
2. **Name the binding constraint.** Rate limits, token throughput, and batch economics are three different ceilings; optimizing the wrong one buys nothing.
3. **A refusal is a failure class.** Treat it as a diagnosable production event, not an edge case to swallow.
4. **Instrument the loop, not just the call.** Traces across tool calls, token and cost metrics, cache diagnostics, and drift detection after a model update.
5. **Judge the judge.** An LLM-as-judge is calibrated against human labels, or it is an opinion with a number attached. Watch for position bias and judge drift.
6. **Route and cache on measured cost**, and separate time-to-first-token from total latency before optimizing either.
7. **Private data, untrusted input and an egress path together is the dangerous trio.** Any two are usually survivable; all three is an exfiltration design.
8. **Irreversible actions get deterministic gates.** A prompt asking an agent to be careful is not a control.
9. **Introduce AI code review in shadow mode** and calibrate it against human review before it is allowed to block a merge.

## Judgment patterns

| If the scenario says | It is probably testing |
| --- | --- |
| "intermittent failures under load" | rate limits against throughput against backpressure |
| "worked in staging, fails in production" | grounding, retrieval, or context-length differences |
| "quality dropped after a model update" | drift detection and regression evaluation gates |
| "the agent did something destructive" | deterministic enforcement and approval gates |
| "costs rose without traffic rising" | cache misses, routing, or context growth per turn |
| "the judge disagrees with reviewers" | calibration, rubric design, position effects |
| "agents conflict on the same files" | worktree isolation and merge strategy |

## On the day

- Answer everything. An unanswered item scores zero, and ten of the seventy are unscored anyway.
- Read how many responses each item wants before reading the options.
- Find the stated constraint, then eliminate. These items usually turn on one.
- Flag and return rather than stalling. 120 minutes over 70 items is about 103 seconds each.

## Traps

- **Assuming Foundations scope is retested.** It is assumed, not repeated. Items go past it.
- **Choosing the most thorough option.** The question usually asks for the right one under a named constraint, not the most complete one.
- **Treating guardrails as filtering only.** Sandboxing, least privilege, and approval gates are the same topic.
- **Forgetting the unscored items exist** and budgeting time as if only 60 questions appear.

---

Facts last verified against the official sources on 2026-12-09. [Study guide](README.md) · [Notes](notes.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
