# Study notes: Associate – Foundations

My working notes from preparing for this exam, organized by blueprint domain. They condense what matters; they do not replace the [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF"), and nothing here comes from the live exam, which is covered by a non-disclosure agreement.

> [!NOTE]
> **Re-prepared on 8 December 2026 against the revised exam.** When the
> blueprint was rewritten on 7 December I read the new guide in full, worked
> back through every official course in the learning path, and rebuilt these
> notes from the revised objectives rather than patching the old ones. Six
> domains, 70 items, 60 scored. The domain weights, names, and emphasis below
> are the ones in force. The edition these notes replaced is preserved in
> [what changed](README.md#what-changed-on-7-december-2026) so the comparison
> is not lost.
>
> The November edition of these notes is kept verbatim in [the archive](../archive/2026-11-edition/associate-foundations-notes.md), next to a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints and what the older preparation is still worth.

How to use these notes: read the [study guide](README.md) first for the facts and blueprint, then work through this page domain by domain, checking that every line reads as obvious to you. Anything that does not is a study target. The order below is by weight, heaviest first, which is also the order I revised in.

## Output evaluation and quality control (20%)

**The largest domain on this paper is checking, not producing.** The exam tests
whether you can tell a wrong answer from a right one, which is a different
skill from getting an answer at all. It stayed the heaviest domain through the
revision, and the revised objectives push it further toward judgment: not just
"is this accurate" but "what standard does this output have to meet, given
where it is going".

```mermaid
flowchart TD
    O[Claude produces an output] --> A{Does it answer the question asked?}
    A -->|No| RE[Reframe the request, do not regenerate]
    A -->|Yes| B{Any claim that matters if wrong?}
    B -->|Yes| V{Does it hold against the source of record?}
    B -->|No| S{Internal draft or external delivery?}
    V -->|No| RE
    V -->|Yes| S
    S -->|External, regulated, or high stakes| HUM[Independently verify, then human review]
    S -->|Internal draft| F[Adapt for audience, channel, and format]
    F --> ACC[Accept]
```

Regenerating is the reflex and rarely the fix. If the output was wrong because
the request was ambiguous, a second attempt is a second guess.

The mindset the exam rewards is professional skepticism applied cheaply:

- Classify every output into one of three states, because the revised objective names them: ready to use, requiring revision, or requiring human correction. Deciding which is the skill; the exam gives you outputs that are plausible and asks which bucket they belong in.
- Treat every specific-looking detail (citation numbers, statistics, names, dates, quoted figures) as unsupported until checked against an authoritative source. Confident tone and self-reported confidence are not accuracy signals.
- Know the failure shapes by name: fabricated citations, confident invented specifics, internal inconsistency, silent omission, and bias inherited from framing.
- Verification techniques are scored material, not attitude: source checking, citation review, and independent confirmation. Independent means a second source, not asking Claude again.
- **Review depth is set by consequence of error, not by output length.** An internal draft and an external deliverable get different standards from the same raw output. Learn to read the scenario for who sees this and what breaks if it is wrong.
- Escalation is a decision with three parts: what must be independently verified, what must be corrected, and what must go to a human regardless. They are not the same list.

Output adaptation is a scored objective in its own right, and the revision
widened it. Selecting the delivery form is part of the work:

| Form | When it is the right answer |
| --- | --- |
| Inline response | Short, conversational, read once and discarded |
| Artifact | Substantial, iterated on, or handed to someone else |
| Structured data | Consumed by a system or a spreadsheet, not a reader |
| Code-executed result | **Any computation that has to be exact.** Arithmetic in prose is generated text, not calculation |
| Skill-produced document | A deliverable that must match a house format every time |

That code-execution line is the one I would underline. The exam distinguishes
between a number Claude wrote and a number Claude computed, and expects you to
know that only the second is trustworthy for anything that has to add up.

## Workflow design and integration (18%)

The second-heaviest domain, and the one the revision changed most in character.
It is no longer only "put Claude into the process"; it is "decide what shape the
process should have, and what Claude is allowed to own".

**Delegation criteria.** The objective names them, so learn them as a checklist
and apply it per step rather than per workflow:

- **Reversibility.** Can the step be undone cheaply if it is wrong?
- **Stakes.** What is the cost of an error that gets through?
- **Need for human judgment or empathy.** Some steps are not hard, they are personal.
- **Accountability.** Who answers for the outcome? Accountability does not delegate.

Each step then becomes AI-executed, human-retained, or human-reviewed.

```mermaid
flowchart TD
    ST[One step in a workflow] --> J{Does it need human judgment,<br/>empathy, or a relationship?}
    J -->|Yes| HR[Human-retained]
    J -->|No| AC{Does someone answer<br/>personally for this outcome?}
    AC -->|Yes| RV[Human-reviewed. Claude drafts,<br/>the accountable person signs off]
    AC -->|No| REV{Is it reversible if wrong?}
    REV -->|No| RV
    REV -->|Yes| SK{Are the stakes low?}
    SK -->|Yes| AI[AI-executed]
    SK -->|No| RV
```

**Recognizing over-delegation is explicitly scored**, which means the right
answer is sometimes "a human keeps this", and an option that automates
everything is a distractor. I expect at least one scenario where the attractive
answer is too aggressive. Note where accountability sits in that diagram: it
never routes to AI-executed, because accountability is the one criterion that
cannot be delegated at all.

**End-to-end deliverable workflows.** The pattern to internalize, because it is
the one the objective describes: requirements analysis, then research with cited
sources, then data analysis through code execution, then synthesis into an
actionable plan. Note that each stage has a validation checkpoint between it and
the next; a workflow that only checks at the end is a worse answer.

**Repeatable workflow design.** The test is not "can you do this once" but "will
it come out the same next time, and will it survive being handed to a colleague
who then owns it". That favors Projects, Skills, connectors, and code-executed
steps over clever one-off prompting. Consistency across runs and across users is
the stated goal.

**Capability communication.** A domain objective about talking to people, and it
cuts both ways: do not overstate what Claude can reliably do, and do not
understate it either. The complete answer names three things: what Claude can
and cannot reliably do for this use case, what human oversight is retained, and
what outcome is realistic. Leaving out the oversight is the usual way to get
this wrong.

## Responsible use, data protection, and governance (17%)

Heavier than it looks, and wider than the old governance domain. Three
objectives, and they are different kinds of thinking.

**Use-case appropriateness.** The classification is three-way, not two-way:
appropriate, appropriate with safeguards, or inappropriate. The middle option is
usually the correct one, and the answer has to carry the rationale and the
safeguard, not just the verdict. Inputs to that judgment include task
suitability, delegation limits, **trust in third-party Skills and connectors**,
and the Anthropic Usage Policy.

That third-party trust clause is new emphasis worth sitting with. A Skill or
connector someone else wrote runs inside your context with your data. Treat an
unvetted one as an unvetted dependency.

**Data protection in practice.** The word "practice" is doing work: the exam
wants the operational move, not the principle.

- Classify first. You cannot protect data you have not identified as sensitive, confidential, or regulated.
- Redact and anonymize before upload rather than after a problem.
- **Upload judgment for code-executed analysis** is called out specifically. A file uploaded for analysis is a disclosure decision, and "I only needed two columns" is a reason to upload only two columns.
- Memory and incognito controls are the per-conversation lever: incognito when the work should leave no trace, and memory reviewed and edited when it should.
- All of it sits under organizational policy, which can be stricter than the product's defaults and usually is.

**Policy, ethics, and diligence.** Reading usage patterns against policy to find
compliance gaps, and exercising the diligence that AI-assisted work requires:
disclosure where it is expected, and ownership of the output regardless of how
it was produced. The uncomfortable version of this, and the one the exam is
testing, is that using Claude never transfers responsibility for the result.

## Task definition and prompting (15%)

Lighter than it was, and reframed. The heading now leads with *definition*,
which is the clue: the exam is about specifying work precisely, and prompting is
how that specification gets expressed.

- **Prompt construction** is structural, not stylistic: role, context, task, output format, constraints. The objective adds a clause worth memorizing, that you must supply *the context Claude does not have by default*. Most underperforming prompts fail there rather than on wording.
- The target is a first response that is fit for purpose. Not a starting point to iterate from, a usable answer. That is a higher bar than it sounds.
- **Task decomposition and sequencing** for deliverables too large for one request: staged prompts, follow-ups, Project workflows, and validation checkpoints between steps. Prompting strategy differs by task type, so the decomposition is not one shape.
- **Prompt diagnosis** is its own objective and the most testable. Given a weak prompt and its output, attribute the deficiency: missing context, ambiguous instruction, absent constraint, or wrong strategy for the task type. Then judge whether to iterate, restart, or change approach. Those four causes are a closed list worth learning as one, because the exam's distractors are the other three.

## Capability, model, and context selection (15%)

The old product-and-model domain, widened to include context. Three objectives.

**Capability selection.** Know what each surface is actually for, because the
question is which combination accomplishes the task:

| Capability | What it is for |
| --- | --- |
| Chat | Single-thread work, no persistence needed |
| Projects | Recurring work with shared instructions and knowledge |
| Artifacts | Output that will be iterated on or handed over |
| Research | Multi-source work that needs citations |
| Code execution | Analysis and any computation that must be exact |
| Skills | A repeatable procedure or an output format that must not drift |
| Connectors | Live access to a source of record |
| Memory | Continuity across sessions without re-explaining |

**Model and effort selection.** The exam asks you to match tier and effort to a
task's quality, speed, and cost requirements, and it expects you to **recognize
when the faster, lower-cost option is the right choice**. That clause is there
because reaching for the most capable model by reflex is the common error. You
also have to defend the selection against the alternatives, which means knowing
why the others fail, not just why yours works.

**Context and memory management.** The decision set is restart, summarize,
persist to a Project, or rely on memory, and they are not interchangeable.
Memory quality is maintained actively: review it, edit it, delete what is wrong,
and use incognito chats for work that should not enter it. Stale memory is worse
than no memory, because it is confidently wrong.

## Configuration and knowledge management (15%)

This domain kept its name through the revision. Four objectives, and the last
one is the interesting one.

**Project configuration.** The recurring judgment is instruction versus
knowledge source versus Skill for a given requirement:

- An **instruction** shapes behavior. Use it for how to act.
- A **knowledge source** supplies facts. Use it for what to know.
- A **Skill** encodes a procedure or a format. Use it for how to produce.

Scoped memory and keeping unrelated work streams isolated are part of the same
objective. Isolation is a feature, not an oversight: one Project per work stream
beats one Project that knows everything.

**Connector and knowledge management.** The upload-versus-connector trade-off is
freshness against control. A connector to Google Drive or Gmail stays current
and widens the access surface; an upload is a frozen, scoped copy. Connected
knowledge has to be kept current, relevant, and **free of noise**, and curating
uploads is explicit work. A Project with forty stale documents performs worse
than one with four good ones.

**Persistent-instruction design.** The division of labor is the thing to learn:
persistent instructions carry what is always true, and per-request prompts carry
what is true this time. Putting today's specifics into persistent instructions
is how configurations rot.

**Configuration lifecycle and degradation.** Given an established setup whose
output quality has shifted, attribute the degradation to the responsible layer.
The candidate layers are a closed list: instructions, knowledge freshness, Skill
versions, and accumulated memory. This is a diagnostic objective, and the method
is to isolate one layer at a time rather than rebuild everything. Worth
practising, because nothing in the old blueprint tested it this directly.

## Recall list

Facts I wanted cold rather than reasoned out:

- 70 items, 60 scored, 10 unscored and unmarked. Scaled 100 to 1000, pass at 700.
- Six domains. Output evaluation and quality control is the heaviest at 20%; workflow design and integration is next at 18%.
- Mixed item formats, not multiple choice throughout.
- The three output classifications: ready to use, requiring revision, requiring human correction.
- The four delegation criteria: reversibility, stakes, need for human judgment or empathy, accountability.
- The four prompt deficiency causes: missing context, ambiguous instruction, absent constraint, wrong strategy for the task type.
- The four degradation layers: instructions, knowledge freshness, Skill versions, accumulated memory.
- The three appropriateness verdicts: appropriate, appropriate with safeguards, inappropriate.
- Computation that must be exact goes through code execution, never prose.
- Independent confirmation means a second source, not a second generation.

If a line above does not feel obvious, that is the next thing to study, and the
[official course](README.md#the-official-learning-path) that covers it is linked
from the study guide.
