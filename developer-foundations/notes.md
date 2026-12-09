# Study notes: Developer – Foundations

My working notes from preparing for this exam, organized by blueprint domain. They condense what matters; they do not replace the [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF"), and nothing here comes from the live exam, which is covered by a non-disclosure agreement.

> [!NOTE]
> **Re-prepared on 8 December 2026 against the revised exam.** When the
> blueprint was rewritten on 7 December I read the new guide in full, went back
> through the official courses and the API documentation they point at, and
> rebuilt these notes from the revised objectives rather than editing the old
> ones. Eight domains, 70 items, 60 scored. The weights and domain names below
> are the ones in force; the edition these replaced is preserved in
> [what changed](README.md#what-changed-on-7-december-2026).
>
> The November edition of these notes is kept verbatim in [the archive](../archive/2026-11-edition/developer-foundations-notes.md), next to a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints and what the older preparation is still worth.

How to use these notes: read the [study guide](README.md) first for the facts and blueprint, then work through this page domain by domain. The order is by weight, heaviest first. Anything that does not read as obvious is a study target.

Two shifts from the previous edition are worth stating before the detail, because they changed how I studied rather than just what I studied. Evaluation went from a 2.6% afterthought to a 10% domain, and Claude Code went from 3.1% to 8%. Neither is something you can absorb from reading. I built evals and used Claude Code as a daily driver, because those are the only ways I know to make that material stick.

## Applications and integration (20%)

The heaviest domain, and the one closest to code you have actually written.

**Messages API mechanics.** The objective enumerates what is in scope, so I
treated it as a checklist and made sure I could write each one from memory
rather than recognize it:

- Message structure and the alternating-turn contract
- Tool use: definition, the tool-use stop reason, returning results, the loop
- Streaming, including the event sequence and terminal-event semantics
- Vision, thinking, prompt caching, structured output
- Stop reasons, and what each one obliges the caller to do next
- Realtime versus batch, and the cost and latency reasons to choose batch

Stop reasons are the highest-yield item in that list. Each one is a branch your
code has to handle, and a question can be built on any of them:

| Stop reason | What it means your code must do |
| --- | --- |
| `end_turn` | Normal completion, use the content |
| `max_tokens` | Output was cut, do not parse it as complete |
| `tool_use` | Execute the tool and continue the loop |
| `stop_sequence` | Your sequence fired, the rest was not generated |
| `refusal` | Do not retry the same request unchanged |

**Application boundary and surface behavior.** This objective is about where
instructions come from and what crosses into the model's context. Claude reads
a system prompt, a user turn, a tool result, and a retrieved document
differently, and a design that mixes those up is the defect the question is
pointing at. Ask on every scenario: what content crosses the boundary, who
controls it, and is it being treated as instruction or as data.

**Configuration and SDLC integration.** Named artifacts, so know them
concretely: `CLAUDE.md` files and their hierarchy, `settings.json`, model
version pinning, prompt versioning, plugin dependencies, and CI integration.
The scored skill is assessing how one configuration change affects each
environment. Pinning is the recurring theme: an unpinned model version means
your prompt's behavior can change without your code changing.

**Integration resilience.** A diagnosis objective, and the error classes are
the thing to learn, because retry logic that does not distinguish them is the
classic defect:

- **Rate limit.** Retry with backoff, respect the retry hint.
- **Overloaded.** Retry with backoff, it is transient and not your fault.
- **Invalid request.** Never retry. The request is wrong and will stay wrong.
- **Timeout.** Retry may be safe, but only if the operation is idempotent.

```mermaid
flowchart TD
    E[Request failed] --> C{Which error class?}
    C -->|Invalid request| NO[Do not retry. Fix the request]
    C -->|Rate limit| BO[Back off, respect the retry hint]
    C -->|Overloaded| BO
    C -->|Timeout| ID{Is the operation idempotent?}
    ID -->|Yes| BO
    ID -->|No| CHK[Check whether it already succeeded, then decide]
    BO --> LIM{Attempts exhausted?}
    LIM -->|No| RETRY[Retry]
    LIM -->|Yes| FB[Fall back or surface the failure]
```

Blanket retry on all four is the wrong answer and will be offered. The timeout
branch is the one worth tracing slowly: a timeout tells you the response did not
arrive, not that the work did not happen, so retrying a non-idempotent operation
can double it. The other named defect shapes are mishandled streaming events,
terminal-event semantics, and faulty multi-format ingestion through the Files
API.

## Agents and workflows (17%)

Promoted and broadened. The revision made the architectural choice explicit,
and added the runtime question on top of it.

**Workflow or agent.** The decision rests on error tolerance and audit
constraints as much as on task complexity. A workflow has a path you wrote and
can audit; an agent decides its own path. If the scenario stresses
predictability, approval, or an audit trail, the workflow is the better answer
even when the task is complex.

```mermaid
flowchart TD
    S[A task to automate] --> K{Are the steps knowable up front?}
    K -->|Yes| W[Workflow. You own the path and can audit it]
    K -->|No| T{Can a wrong step be tolerated or undone?}
    T -->|No| HG[Workflow, or an agent gated at the irreversible step]
    T -->|Yes| A{Does it need an auditable decision trail?}
    A -->|Yes| HG
    A -->|No| AG[Agent. It chooses its own path]
    AG --> R{Who must own the sandbox and the data?}
    R -->|We must| SH[Self-hosted harness]
    R -->|Platform may| MG[Managed, sandboxed runtime]
```

The second half of that diagram is the part the revision added. Architecture and
runtime are separate questions, and a scenario can force a workflow on audit
grounds while still leaving the runtime choice open.

**Execution environment is now a separate decision.** The objective names the
split: a self-hosted harness, or a managed, sandboxed agent runtime. Self-hosted
means you own the loop, the compute, and the sandbox; managed means the platform
runs the loop and hosts the tool-execution environment. Data custody,
operational ownership, and session state are what decide it.

**Agent SDK construction and hooks.** The phrase to hold onto from the objective
is that hooks make required actions execute *deterministically rather than at
the model's discretion*. That is the whole point of a hook. If a scenario says
an action must always happen, the answer is not a better prompt.

**Agent pattern diagnosis.** Given a trace of a misbehaving agent, name the
missing or misapplied pattern. The candidates are a closed list and worth
learning as one:

- Tool-use loop termination (the agent never stops)
- Subagent isolation (contexts bleeding into each other)
- Memory (the agent re-derives what it already established)
- Context-window management (the agent degrades as the session grows)

## Prompt and context engineering (15%)

Four objectives, and the revision tilted them toward keeping a fix in place
rather than finding one.

**Context management for long-running sessions.** Named techniques: compaction,
tool-output pruning, subagent isolation, and criteria for starting a fresh
session. Tool-output pruning is the one developers underuse. A verbose tool
result is permanent context cost for a transient piece of information.

**Prompt revision.** The framing is specific: close a gap that regression
evaluations have exposed, "closing the gap and keeping it closed". The levers
are instruction clarity, system-versus-user placement, zero-, single-, or
multi-shot examples, output constraints, and input sanitization. The
"keeping it closed" clause means the complete answer includes the regression
test, not just the edit.

**Structured output and defensive parsing.** Two layers, and the exam expects
both: strict schema validation on the way out, and defensive parsing of
free-text fallbacks so downstream code survives output that does not conform.
Trusting the schema alone is the incomplete answer.

**Grounding and source citation.** The three parts are grounding answers in
supplied documents, citing the source, and returning "not found" when the
documents do not contain the answer. That third part is the one that gets
dropped and the one that matters, because a model that will not say "not found"
will invent. The accompanying decision is full document set in context versus
retrieving relevant passages, decided on corpus size, cost, and freshness.

## Model selection and optimization (12%)

**Generation mechanics.** Tokens, context windows, sampling and
non-determinism, and model options including adaptive thinking and effort
levels. The scored verb is to predict, explain, and control an observed
behavior, so the questions are shaped as "here is what happened, why".
Non-determinism is the one to be precise about: identical input can produce
different output, and that is expected rather than a bug to fix.

**Model tier selection and release planning.** Quality, latency, and cost
against binding constraints, plus planning for behavior change across model
releases using regression evaluations. The word *binding* is doing work: a
constraint that is not binding does not drive the choice.

**Cost diagnosis and optimization.** Find the dominant cost driver first, then
pick the optimization that addresses it, then quantify the expected impact.
Prompt caching is the deepest item here and the revised objective is specific
about it: single, layered, and rolling breakpoints, and checkpoint placement.
The rule that makes caching work is that stable content must precede dynamic
content, because a cache hit depends on an identical prefix. A system prompt
after a timestamp caches nothing.

Batch processing and token budgets are the other two levers. Match the lever to
the driver: caching for repeated prefixes, batch for latency-tolerant volume,
budgets for runaway generation.

## Eval, testing, and debugging (10%)

A real domain now, nearly four times its former weight. Two objectives.

**Evaluation design.** The named components are LLM-as-judge harnesses
*calibrated against human-labeled data*, golden sets, regression tests, and
behavioral checks, and the requirement to select defensible metrics. The
calibration clause is the one to remember: an uncalibrated judge measures its
own preferences. A judge agreeing with itself is not evidence.

**Failure-mode diagnosis.** Name the mode, then locate it, then fix the cause.
The modes are a closed list: hallucination, refusal, under-acting, context loss,
format drift, inconsistent output. The locating step is the discriminator the
exam is built on, because the fix differs entirely:

```text
Format drift in the parsed result
  ├── integration layer? → the parser is too permissive, or the schema is unenforced
  └── model output?      → the prompt lacks an output constraint, or needs structured output
```

"Under-acting" is worth sitting with, since it is easy to miss: the model does
part of the task and stops, and nothing errors. Length limits, an
over-constrained prompt, or a decomposition that never asked for the rest.

## Tools and MCP (10%)

**Tool design and response shaping.** A tool is an interface you are designing
for a model, and the objective lists every part: the function schema, a
description that drives correct invocation, response shaping, error handling,
the choice of execution side, and an approval pattern.

Response shaping is the piece most often skipped. The model receives the tool's
output as context, so a tool that returns a whole record when the model needs
one field has spent context on nothing. Minimal and actionable is the standard.

The description is the second: it is a prompt, not documentation. Most tools
that get called at the wrong time are described badly, not schematized badly.

**MCP** is the standard interface for exposing tools and data to a model.
Learn the server-and-client relationship, what a server exposes, and the trust
boundary: an MCP server's response is untrusted content entering your context.

## Claude Code (8%)

Up from 3.1%, which means the exam now expects real familiarity rather than
awareness.

**Operation across surfaces.** CLI, desktop, IDE, web, and mobile. Session
management, the `CLAUDE.md` hierarchy and precedence, `settings.json`,
permission modes, headless and streaming modes, and the built-in commands. The
hierarchy and precedence item is the most testable because it has a definite
answer: more specific scope wins over less specific.

**Customization and extension.** Given a repeatable team workflow, choose the
mechanism, then author and package it. The choice is the question:

| Mechanism | Fits |
| --- | --- |
| Skill | A procedure or output format that must be consistent |
| Plugin | A bundle distributed to a team |
| Rules file | Standing constraints on how work is done |
| Hook | Something that must happen deterministically on an event |
| Subagent | Work that needs its own isolated context |
| Slash command | A prompt a person invokes on demand |

Hook versus Skill is the pairing to get right. A hook fires whether the model
decides to or not; a Skill is available for the model to use.

## Security and safety (8%)

Small but concentrated, and the objectives are prescriptive enough to learn
directly.

**Prompt injection and jailbreak defense.** The scenario is an agent processing
untrusted content. The answer is layered mitigation that prevents data leakage
and unintended actions *without breaking the agent's function*. That last clause
rules out the tempting answer of removing the capability.

**Deterministic guardrails and least privilege.** The standard is that
destructive actions cannot execute even under adversarial instruction. "Cannot"
is the word: a prompt that asks the model not to do something is not a
guardrail. Hooks as deterministic enforcement, least privilege on tool access,
layered rather than single-point.

**API key and credential handling.** Concrete and memorizable:

- Server-side proxying, never embed a key in a client.
- Workspace-scoped keys for applications; admin keys are not application credentials.
- Separate keys per environment.
- Rotate, and monitor access.
- No key exposed beyond its intended scope, including in logs, error messages, and traces.

## Recall list

Facts I wanted cold rather than reasoned out:

- 70 items, 60 scored, 10 unscored. Scaled 100 to 1000, pass at 700.
- Eight domains. Applications and integration is heaviest at 20%; agents and workflows is next at 17%.
- Evaluation is 10%, up from 2.6%. Claude Code is 8%, up from 3.1%.
- The five stop reasons and the obligation each one creates.
- The four error classes, and that invalid request is never retried.
- The six failure modes: hallucination, refusal, under-acting, context loss, format drift, inconsistent output.
- The four agent patterns: loop termination, subagent isolation, memory, context-window management.
- Caching requires stable content before dynamic content.
- An LLM judge must be calibrated against human-labeled data.
- A hook executes deterministically; a prompt requests. They are not substitutes.
- Grounded answering includes returning "not found".

If a line above does not feel obvious, that is the next thing to study, and the
[official course](README.md#the-official-learning-path) that covers it is linked
from the study guide.
