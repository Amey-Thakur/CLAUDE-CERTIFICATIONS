# Mock exam 1: Architect – Professional

A timed practice exam in the official style. Unlike the [practice questions](practice-questions.md), the domains are hidden and the answers sit at the end, so this measures readiness rather than teaching. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A retailer wants Claude to answer product questions from a 40,000-document catalog that changes daily. Which architecture fits?

- A. Fine-tune a model on the catalog nightly
- B. Load the catalog into the system prompt
- C. Retrieval over an index refreshed as the catalog changes, with the model answering from retrieved context
- D. An autonomous agent that browses the public website

**2.** After a re-index, your retrieval system returns semantically similar but commercially wrong products. Which investigation comes first?

- A. The generation prompt
- B. The model version
- C. The user interface
- D. Chunking and embedding configuration, and whether the index was rebuilt consistently

**3.** An agent used by 300 employees exposes 45 tools across eight systems. Selection quality is degrading. What is the architectural response?

- A. Scope toolsets per task or role, with progressive discovery for the rest
- B. Shorten all tool descriptions
- C. Merge tools into a few multi-mode tools
- D. Replace the agent with a larger model

**4.** A summarization feature is going to production. Quality is subjective: two reviewers often disagree about which of two summaries is better, and there are no reference summaries for most of the inputs. The team needs an evaluation it can run on every change. Which design best fits?

- A. Exact match against reference summaries, scoring a summary as correct only when it matches one of them.
- B. A rubric covering the failure modes that matter, applied by model graders and periodically audited by humans on a labeled set.
- C. Average output length compared with the references, on the basis that length tracks how complete a summary is.
- D. User thumbs-up counts alone, collected from the feature itself once it is in front of real people.

**5.** A prompt change is expected to improve a classifier's handling of ambiguous cases. The team has a regression set, live traffic it can split, and metrics agreed in advance. Someone suggests simply shipping it and watching for complaints. What is the disciplined sequence before it reaches all users?

- A. Ship it and monitor complaints, which is the fastest way to learn how the change behaves on real traffic.
- B. A team vote on the change, followed by rollout once there is agreement that it reads better than the current one.
- C. Regression evaluation, then a controlled A/B against the current prompt on predefined metrics, then rollout.
- D. Rollout accompanied by a feedback form, so that users can report anything which seems wrong to them.

**6.** A hospital system requires that protected health information never reach the model provider, while clinicians need free-text search. Which design satisfies both?

- A. A policy instructing clinicians not to type identifiers
- B. A system prompt instructing the model to disregard PHI
- C. Restricting the feature to structured queries only
- D. A de-identification layer that removes or tokenizes PHI before the call, with local re-association and auditing

**7.** A claims system processes forty thousand cases a month. Reviewing all of them is not affordable, and the team holds both a confidence signal per case and the payout value at stake. Proposals include reviewing everything, a random tenth, or only what customers complain about. What is the correct application of human review at scale?

- A. Route by confidence and consequence, so low-confidence and high-impact cases reach humans while routine cases flow through.
- B. Review every output regardless of risk, so that nothing reaches a customer without a person having read it first.
- C. Review a fixed ten percent sample chosen at random, which gives an unbiased estimate of the system's quality.
- D. Review only what users complain about, which concentrates the effort where harm has actually been reported.

**8.** An executive sponsor demands a single accuracy number for a system whose performance varies sharply by document type. What does a competent architect present?

- A. The highest observed number
- B. Performance broken out by document type with the aggregate, the measurement method, and what the business outcome is after human review
- C. A refusal to quantify
- D. An average weighted to look favorable

**9.** Reviewers correct about one output in six, and their corrections are made in a downstream tool and never reach the solution. What is missing from the architecture?

- A. A better model for the generation step
- B. A feedback path that captures each correction against the case that produced it, so corrections become evaluation data and prompt or retrieval evidence
- C. More reviewers, to keep pace with the volume
- D. A report of how many outputs were corrected

**10.** A document intake process always runs the same four steps in the same order: classify, extract, validate, route. Each step's output is checkable and the path never varies from one document to the next. An architect is asked why a workflow is preferred over an agent here. Which is the correct reason?

- A. Workflows are always more accurate than agents on document work of this particular kind.
- B. Agents cannot process documents, which makes them unsuitable for an intake pipeline from the outset.
- C. Workflows use less context, and that is what makes them cheaper to run at the volumes involved here.
- D. The processing path is known in advance, so deterministic orchestration is cheaper, testable, and auditable.

**11.** An application sends an identical 12,000-token policy preamble on every request. Which optimization addresses both latency and cost?

- A. Ordering the static preamble first and enabling prompt caching
- B. Splitting the preamble across two requests
- C. Summarizing the preamble with the model at request time
- D. Moving the preamble into a few-shot block

**12.** Four teams each need the same document-formatting procedure applied identically, and each currently keeps its own copy of the instructions. What is the appropriate mechanism?

- A. A longer shared system prompt containing the procedure
- B. Package the procedure once as a Skill the teams invoke, so there is a single versioned definition rather than four copies
- C. A document describing the procedure for each team to paste in
- D. A template file in a shared drive

**13.** An agent in production failed once last month and has not reproduced the fault since. The team has its final outputs, aggregate latency charts, and a feedback widget. None of those explains which tool call or retrieved document led the agent astray. What should observability capture to make incidents diagnosable?

- A. Final outputs only, read closely for the point at which the agent's reasoning first went wrong.
- B. Aggregate latency metrics only, which show the moment the system's behavior departed from its normal range.
- C. Traces of tool calls, retrieved context, and decision points alongside the outputs themselves.
- D. User feedback only, since the people affected by a failure are best placed to describe what went wrong.

**14.** A partner team wants to adopt your Claude Code setup. What makes adoption durable rather than a one-time handoff?

- A. A recorded walkthrough
- B. A shared chat channel
- C. Individual coaching sessions
- D. Version-controlled shared configuration, common skills and commands, and an onboarding path that new engineers follow

**15.** An agent can both read and modify production customer records. At present one credential grants both, every modification is logged for later review, and the system prompt asks the model to be careful. A wrong write has already reached a customer. Which change best reduces the risk?

- A. Separating read and write capabilities, granting write access only where the role requires it, and gating writes behind explicit approval.
- B. Logging modifications for later review, so that any wrong write can be found and corrected after the fact.
- C. Requiring a longer system prompt about caution, setting out when a modification is and is not appropriate.
- D. Running the agent during business hours only, so that somebody is always available at the time it acts.

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Solution Design and Architecture | Frequently changing knowledge belongs in retrieval, not in weights or a context window |
| 2 | D | Integration | Degradation following a re-index points at chunking, embeddings, and index consistency |
| 3 | A | Integration | At large tool counts, scoping and progressive discovery preserve selection quality |
| 4 | B | Evaluation, Testing, and Optimization | Subjective quality becomes measurable through rubrics, labeled sets, and mixed methodology |
| 5 | C | Evaluation, Testing, and Optimization | Prompt changes are production changes: regression first, then a controlled comparison |
| 6 | D | Governance, Safety, and Risk Management | Compliance boundaries are enforced architecturally before data crosses, and audited |
| 7 | A | Governance, Safety, and Risk Management | Confidence and consequence routing makes human review affordable and effective |
| 8 | B | Stakeholder Communication and Lifecycle Management | Honest segmentation plus method and end-to-end outcome is what earns and keeps trust |
| 9 | B | Solution Design and Architecture | Corrections are the highest-quality labeled signal the system will ever get; an architecture that discards them cannot improve from its own operation |
| 10 | D | Solution Design and Architecture | Known path, deterministic orchestration; autonomy earns its complexity only when the path is not known |
| 11 | A | Claude Models, Prompting, and Context Engineering | A stable cached prefix cuts time-to-first-token and per-request cost together |
| 12 | B | Claude Models, Prompting, and Context Engineering | A repeatable procedure that must not vary between users is what a Skill is for; copies diverge, and a longer system prompt carries it on every request whether needed or not |
| 13 | C | Evaluation, Testing, and Optimization | Without traces of tool calls and retrieved context, failures cannot be localized to a layer |
| 14 | D | Developer Productivity and Operational Enablement | Shared, versioned configuration with an onboarding path is what makes adoption stick |
| 15 | A | Integration | Least privilege plus approval gates on writes reduces the surface rather than monitoring it |

## Interpreting your score

| Raw score | Reading |
| --- | --- |
| 13 to 15 | Comfortable. Review misses and book the exam |
| 10 to 12 | Close. Target weak domains, and do not neglect governance and stakeholder material, which together are 28% of the real exam |
| 7 to 9 | More study needed. Build or dissect an end-to-end system with retrieval, evaluation, and observability |
| 6 or fewer | Start from the exam guide and the engineering articles in [official resources](../guide/resources.md) |

This scale is a study aid, not a predictor. The real exam reports a scaled score from 100 to 1,000 with 720 to pass.

Tally misses by domain; two or more in one domain marks your next study target, as the real score report's percent-correct breakdown would.

---

Written by the maintainer for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock 2](mock-exam-2.md) · [Mock 3](mock-exam-3.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
