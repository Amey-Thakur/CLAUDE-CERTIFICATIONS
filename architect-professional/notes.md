# Study notes: Architect – Professional

My working notes from preparing for this exam, organized by blueprint domain. They condense what matters; they do not replace the [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF"), and nothing here comes from the live exam, which is covered by a non-disclosure agreement.

> [!NOTE]
> **Re-prepared on 8 December 2026 against the revised exam.** When the
> blueprint was rewritten on 7 December I read the new guide in full, worked
> back through the courses and the architecture documentation they reference,
> and rebuilt these notes from the revised objectives rather than editing the
> old ones. Seven domains, 70 items, 60 scored. The weights and domain names
> below are the ones in force; the edition these replaced is preserved in
> [what changed](README.md#what-changed-on-7-december-2026).
>
> The November edition of these notes is kept verbatim in [the archive](../archive/2026-11-edition/architect-professional-notes.md), next to a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints and what the older preparation is still worth.

This is the professional-level paper, and the difference from the foundations exams is not difficulty but altitude. Almost every objective is phrased as *evaluate*, *select under constraints*, or *identify what fails first*. You are not asked whether something works. You are asked which of four things that all work is correct given a stated ceiling, and why the other three fail. I found that studying this exam meant practicing a habit more than memorizing a syllabus: for every architecture, name the binding constraint, then name the component that breaks first.

The order below is by weight, heaviest first.

## Integration (21%)

The heaviest domain, and the broadest. Eight objectives. If you have limited
time, this is where it goes.

**Least-privilege tool configuration.** Evaluate a tool configuration and decide
what to remove, scope down, or replace with a more context-efficient access
pattern. Two principles are at work and they reinforce each other: least
privilege limits damage, and minimal footprint limits context cost. A tool the
agent does not need is both a risk and a bill.

**Authentication and authorization posture.** Find credential exposure and
privilege escalation risks, and specify the mitigation for each. "For each" is
the grading hint; a single mitigation for several distinct risks is an
incomplete answer.

**Relieving the binding performance constraint.** The candidate levers are
retrieval depth, model tier, caching, and call pattern. The system's dominant
constraint is either accuracy or latency, and the correct change relieves it at
least cost to the other. This is the domain's signature question shape, and the
trap is a change that helps the constraint that was not binding.

**Instrumentation and monitoring gaps.** A failure went undetected at scale.
Name the monitoring that would have surfaced it. Work backward from the failure:
what signal would have moved, and was anything watching it?

**Retrieval architecture selection.** Three options, chosen on corpus
characteristics, query pattern, and latency and cost limits:

| Architecture | Fits |
| --- | --- |
| Pre-built RAG pipeline | Large, stable corpus; predictable queries; latency matters |
| Agentic search with tools | Exploratory or multi-hop queries; corpus too varied to index well |
| Full-corpus context | Corpus small enough to fit; freshness and simplicity win |

```mermaid
flowchart TD
    Q[A corpus and a query pattern] --> FIT{Does the whole corpus fit in context,<br/>within budget?}
    FIT -->|Yes| FULL[Full-corpus context. Freshest, simplest]
    FIT -->|No| HOP{Are queries multi-hop or exploratory?}
    HOP -->|Yes| AG[Agentic search with tools]
    HOP -->|No| LAT{Is latency tightly bound?}
    LAT -->|Yes| RAG[Pre-built RAG pipeline]
    LAT -->|No| AG
    RAG --> CR[Specify contextual retrieval<br/>and the fallback for a miss]
```

When indexing is chosen, the objective also wants the contextual-retrieval and
fallback configuration. A retrieval design with no fallback for the miss case is
incomplete.

**Connection mechanism selection.** MCP, direct API or CLI, and agent-to-agent
handoff, judged on latency, security, and statefulness. Statefulness is the
discriminator people skip.

**Progressive discovery versus monolithic context loading.** Load everything up
front, or discover as needed. Decided on context demands and latency tolerance.
Progressive discovery costs round trips and saves context; monolithic loading
does the reverse. Say which currency the scenario is short of.

**Production reliability controls.** Given error traces or throughput data, name
the control:

- Rate-limit handling, for throttling
- Retry and backoff, for transient failure
- **Idempotency for side-effecting tools**, so a retry does not act twice
- Fallback routing, for sustained unavailability

The objective adds "without introducing duplicate effects", which points
straight at idempotency. If a tool has a side effect and the design retries it,
the answer is idempotency, not a better retry policy.

## Solution design and architecture (18%)

Six objectives, and the revision added the deployment-surface question, which
is new material rather than a reweighting.

**Task delegation between Claude and humans.** Justify each assignment against
reversibility, stakes, and accountability. Same three criteria as the Associate
paper, applied to a described business process rather than a personal workflow.

**End-to-end architecture evaluation.** Input, processing, output, feedback.
Does it satisfy stated scalability, maintainability, and access-control
requirements, and **which component fails first** under a specified load or
trust condition. That second half is the harder and more characteristic ask.

**Architectural pattern selection.** Workflow, agentic, augmented-LLM, and
Skills-based, chosen under reuse, governance, and risk-profile constraints. The
objective asks you to justify the delegation boundary the pattern establishes,
which is a useful way to think about it: each pattern draws a different line
between what the system decides and what a person decides.

**Orchestrator and subagent decomposition.** Evaluate a decomposition against
observability and error-recovery requirements, and find where task boundaries,
control flow, or result synthesis will fail. Result synthesis is the most
commonly broken of the three: subagents each succeed and the combination is
incoherent.

**Value-based architectural decisions.** Maximize measurable business outcome
under a cost or SLA ceiling, weighing competing proposals against stated value
pillars: efficiency, transformation, productivity, solution cost, and
performance SLAs. A technically superior option that breaches the ceiling is
wrong, and this domain will offer it to you.

**Deployment surface and agent runtime selection.** New in this edition and
worth studying deliberately. Two independent choices:

- **Surface**: Anthropic API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry
- **Runtime**: Messages API loop, self-hosted Agent SDK or headless Claude Code, Claude Managed Agents

Chosen under data residency, compliance, model-availability, and
operational-ownership constraints. The trade-offs the objective names are
latency, feature availability, hosting, session state, sandboxing, and data
custody. Two points I had to learn rather than infer: feature availability is
not uniform across surfaces, so a feature a design depends on may not exist on
the surface compliance forces you onto; and the runtime choice decides who owns
the sandbox, which is a data-custody question before it is an operational one.

## Evaluation, testing, and optimization (17%)

Seven objectives. The through-line is that an evaluation is an instrument, and
an instrument can be wrong.

**Evaluation coverage gaps.** A failure reached production. Which metric
dimension was missing? The dimensions are a closed list: accuracy,
groundedness, latency, cost, safety, security. Learn it, because the question is
usually answerable by elimination once you can enumerate them.

**Deriving evaluations from business processes.** Which part of a business
process constitutes a valid evaluation for the decision it must support, whether
that decision is a model change, a prompt change, or a release gate. The success
criterion comes from the business outcome, and the test-methodology mix must
cover the deployed distribution. An eval on inputs that do not resemble
production traffic is not evidence.

**LLM-as-judge design and bias.** Judge results disagree with human review.
Identify the responsible bias and correct it:

| Bias | What it looks like |
| --- | --- |
| Position | The option presented first or last wins too often |
| Verbosity | Longer answers score higher regardless of quality |
| Self-preference | The judge prefers output from its own model family |
| Judge drift | Scores move over time with no change in the system |

**Experimental design for configuration comparison.** Within a sample and cost
budget, produce an interpretable comparison of two configurations, **including
the number of trials per case needed to separate the configuration effect from
run-to-run variance**. That clause is the whole objective. Model output is
non-deterministic, so one run per case cannot distinguish a real difference from
noise, and an answer that compares single runs is wrong however elegant it
looks.

**Root-cause isolation from logs and traces.** Among prompt failure, retrieval
failure, hallucination, tool or subagent error, and model mismatch. Five
candidates; learn them as a set and practice discriminating them from evidence.
The order of the questions is what makes this tractable, because each one
eliminates a candidate outright:

```mermaid
flowchart TD
    F[A failing output, with its trace] --> T{Did a tool or subagent<br/>error or return nothing?}
    T -->|Yes| TOOLERR[Tool or subagent error]
    T -->|No| R{Was the needed source<br/>actually retrieved into context?}
    R -->|No| RF[Retrieval failure]
    R -->|Yes| G{Is the answer contradicted<br/>by what was in context?}
    G -->|Yes| H[Hallucination]
    G -->|No| P{Does the prompt actually ask<br/>for what was expected?}
    P -->|No| PF[Prompt failure]
    P -->|Yes| MM[Model mismatch. The task<br/>exceeds the tier selected]
```

Model mismatch sits last on purpose. It is the conclusion you reach after the
other four are excluded, and reaching for it first is how a real prompt or
retrieval defect gets misdiagnosed as a reason to buy a larger model.

**Cost and latency optimization.** Find where spend or latency is concentrated,
including from cache hit rates, and reduce it without violating the stated
quality floor. The floor is binding.

**Model version migration.** Given a deprecation timeline and regression
results, choose: pin, re-tune prompts, re-baseline evaluations, or defer. Four
options, and the timeline is what makes one of them correct. Pinning buys time
and does not solve anything, which is sometimes exactly right.

## Governance, safety, and risk management (16%)

Six objectives.

**Guardrail placement.** Close a described misuse path without degrading a
stated legitimate use case. Both halves are graded. A control that stops the
misuse and also stops the legitimate use is not the answer.

**Prompt injection surface and controls.** The context includes retrieved
documents, tool results, MCP server responses, and third-party Skills. All four
are untrusted. The control objective is precise and worth quoting to yourself:
prevent untrusted content from **being treated as instruction**. The problem is
not that untrusted text is present, it is that it can act.

**Risk assessment and ranking.** Categories: attack surface, failure modes,
token and quota exhaustion, dependency and supply-chain risk. Rank by exposure.
Quota exhaustion is a risk category here, not an operational annoyance, and
supply-chain risk covers the third-party Skills and MCP servers above.

**Human-in-the-loop checkpoints.** Place gates where actions are irreversible or
high-stakes, and specify gates that pause execution **without stalling
acceptable-risk paths**. Gating everything is the failure mode this objective is
built to catch.

**Architectural controls for compliance obligations.** Candidate controls: data
residency and deployment surface, retention and zero-data-retention
configuration, PII detection and redaction, audit logging, and tenant
isolation. The verb in the objective is *evidences* the obligation. A control
that satisfies a requirement but produces no record of doing so does not
evidence it, and audit logging is often the missing piece.

**Bias source identification and mitigation.** Outputs or a dataset show
disparate results across groups. Distinguish data bias from prompt-framing bias
from evaluation-design bias, because the mitigation differs completely: fix the
data, fix the prompt, or fix the measurement. Mitigating the wrong source leaves
the disparity in place and hides it.

## Claude models, prompting, and context engineering (13%)

Six objectives.

**Model tier selection.** Every binding constraint has to hold at once, and the
objective asks for the reason each rejected tier fails, not only for the winner.
Latency, cost, and quality are graded together: a tier that clears the quality
bar and breaches the stated latency ceiling is wrong, and so is the cheapest
tier that misses quality. Read the workload profile for which constraint is
binding before comparing tiers at all.

**System prompt diagnosis and revision.** The fault to find is
underspecification, so the remedy is a constraint rather than a longer prompt.
Both halves are graded. The revision must constrain scope, format, and behavior
**without over-constraining legitimate variation**, and an answer that pins the
output so tightly that valid cases are refused fails the second half. That
second half is the trap these items are built around.

**Prompting technique selection.** Match the technique to the observed failure
pattern at the lowest token cost that actually fixes it. The candidate set is
zero-shot, few-shot, prompted reasoning against native thinking, and structured
output. The third pair is separated deliberately: asking for step-by-step
reasoning in the prompt is not the same as allocating thinking, and selecting
the more expensive of the two for a task that does not need it is marked wrong
even when its output would be correct.

**Context composition and token economics.** Analyze composition and caching
behavior against a stated token budget and call volume. The test is where
consumption can be reduced **without losing task-relevant information**, so a
reduction that drops something the task depends on is not a saving. Volume
decides the answer as often as composition does: a change worth almost nothing
per call can be the only sufficient one across the stated call pattern.

**Cache breakpoints and reusable packaging.** One rule does most of the work
here, and it is the same rule the Developer papers test: stable content must
precede dynamic content, or the cache cannot be reused. Place breakpoints so the
invariant prefix is shared across the call pattern, and package the repeated
part as a module or a Skill. A prompt that interleaves one variable field early
invalidates everything after it, which is precisely the arrangement these items
present.

**Reasoning effort and context lifecycle.** For a long-running agent workload,
allocate reasoning effort and choose among context editing, the memory tool, and
compaction to sustain performance across the stated session length under stated
latency and accuracy requirements. The three are not interchangeable: editing
removes what is no longer needed, the memory tool moves state out of the window,
and compaction summarizes what remains. Compaction is lossy by design, so
anything that must survive it is persisted deliberately rather than recalled.
Session length, and what has to outlive it, decide which strategy applies.

## Developer productivity and operational enablement (8%)

Three objectives, and more concrete than the rest of the paper.

**Packaging and distributing Claude Code workflows.** A workflow proven on one
team, spread across an organization. Plugin contents are enumerated: skills,
hooks, subagents, commands, and MCP configuration. Add marketplace and managed
settings. The judgment is which controls are enforced centrally and which are
left to teams, so the workflow **stays safe when it runs unattended**. Anything
safety-critical is enforced centrally, because a team-level setting is a team
that can turn it off.

**Agent SDK and Claude Code configuration.** The permission modes are named in
the objective, so know them as a list and know what each permits: `default`,
`acceptEdits`, `plan`, `auto`, `dontAsk`, and `bypassPermissions`. Plus hooks,
subagent definitions, and headless or CI operation. In an unattended CI context
the permission mode is a safety control, which is the connection the exam is
likely to test.

**Accountability for AI-generated code.** Identify the control that preserves
human ownership of AI-generated code. The principle is the same one the
Associate paper makes in a different register: generation does not transfer
ownership. Review is the control, and review that cannot be skipped is the
stronger form of it.

## Stakeholder communication and lifecycle management (7%)

The lightest domain, and the one most often dismissed. Three objectives, all of
them about documents, and each has a precise failure the exam is looking for.

**Unsupportable commitments in requirements and SLAs.** Find the commitment in
discovery notes or a draft SLA that the architecture cannot meet, then specify
either the requirement clarification or the architectural change that resolves
it. Two routes, and the better one depends on whether the commitment was
necessary in the first place. Commitments about deterministic output, guaranteed
accuracy, or absolute latency are where I would look first.

**Architecture decision records.** A draft ADR fails to address a stakeholder
constraint. The correct revision makes the trade-off and its residual risk
explicit **without overstating certainty about model behavior**. That final
clause is the real content of the objective: a confident claim about how a model
will behave is itself a defect in an ADR.

**Operational handoff completeness.** Find the missing assumption, dependency,
or runbook element that would block the receiving team. Think about what the
team needs on the day something breaks and the author is unavailable: what the
system assumes, what it depends on, and what to do when it misbehaves.

## Recall list

Facts I wanted cold rather than reasoned out:

- 70 items, 60 scored, 10 unscored. Scaled 100 to 1000, pass at 700.
- Seven domains. Integration is heaviest at 21%; solution design is next at 18%.
- The four deployment surfaces and the three agent runtimes, and that the two choices are independent.
- The six permission modes.
- The four judge biases: position, verbosity, self-preference, judge drift.
- The six evaluation dimensions: accuracy, groundedness, latency, cost, safety, security.
- The five root-cause candidates: prompt, retrieval, hallucination, tool or subagent, model mismatch.
- The four risk categories, including token and quota exhaustion.
- The four migration responses: pin, re-tune, re-baseline, defer.
- The three retrieval architectures and what decides between them.
- Idempotency is the control for a retried side-effecting tool.
- Non-determinism means multiple trials per case, or the comparison is uninterpretable.
- An ADR must not overstate certainty about model behavior.

If a line above does not feel obvious, that is the next thing to study, and the
[official course](README.md#the-official-learning-path) that covers it is linked
from the study guide.
