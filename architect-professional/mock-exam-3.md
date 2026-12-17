# Mock exam 3: Architect – Professional

The third and final timed practice exam, with fifteen more questions that appear nowhere else in this repository. Save it for the week you intend to book: taken cold, after the [first](mock-exam-1.md) and [second](mock-exam-2.md) mocks, it is the closest thing here to a readiness check. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A client will not accept a solution whose behavior cannot be explained to their auditor. What does this constrain?

- A. The model family only
- B. The cost model
- C. The architecture, which must make decisions traceable and the controls inspectable
- D. The deployment region

**2.** An application calls one cloud provider's model service directly from a dozen places in its codebase, each passing provider-specific request shapes and parsing provider-specific responses. A second region later requires a different provider. What is the main risk of having built it this way?

- A. Moving later becomes expensive, because the coupling reaches into the application code itself.
- B. Higher token cost, since calls made without an abstraction cannot be batched together before sending.
- C. Lower accuracy, since provider-specific request shapes constrain the way prompts can be written.
- D. Slower responses, since every call site establishes its own connection to the service independently.

**3.** A solution must serve users in two regions with different data residency rules. What follows?

- A. One deployment in the cheaper region
- B. A single deployment with encryption in transit
- C. Whichever region has the lowest latency
- D. Separate deployments whose data stays within each region's boundary

**4.** A requirement is stated as make it as accurate as possible. What should the architect do?

- A. Choose the largest model and optimize from there
- B. Establish the accuracy the use case actually needs and what an error costs
- C. Build the most complex design the budget allows
- D. Defer the question until after the pilot

**5.** Two components each work correctly but the system fails intermittently at their boundary. What does this suggest?

- A. One component needs a larger model
- B. The contract between them is underspecified, particularly for edge and error cases
- C. The system needs more components
- D. The failure is transient and can be retried

**6.** A design proposes storing every model interaction indefinitely. What should the architect raise?

- A. Nothing, retention is always safer
- B. That storage is expensive
- C. That it will slow the system
- D. Why the data is needed, for how long, and what obligations retention creates

**7.** A pricing agent states a discount tier with complete assurance and is wrong about one case in fifty. Asking it to double-check returns the same answer, and a second model agrees with the first about as often as the first is right. How should a solution handle a model that is confident and wrong?

- A. Design so that consequential outputs are verified against something independent of the model.
- B. Trust the confidence signal, which is the model's own assessment of how far its answer can be relied on.
- C. Ask the model to double-check, giving it a second opportunity to notice the error for itself.
- D. Use two models and take the answer they agree on, since agreement between them is evidence of correctness.

**8.** An evaluation shows 94% accuracy. What else must be known before this is actionable?

- A. The model version only
- B. The token cost of the evaluation
- C. What the 6% look like, and what each failure costs
- D. How long the evaluation took

**9.** The model behind a production classifier is updated to a new version. The options on the table are to assume compatibility, to watch more closely for a week, to roll back automatically if complaints rise, or to re-run the evaluation suite first. What should happen before the change reaches production traffic?

- A. Nothing, since versions are compatible and the interface has not changed in any respect that matters.
- B. Increase monitoring for a week, so that any regression shows up in the metrics reasonably quickly.
- C. Roll back automatically if complaints rise, which limits how long any regression is able to persist.
- D. Re-run the evaluation suite before the change reaches production traffic.

**10.** A stakeholder asks why the solution cannot simply be fully automated. What is the most useful answer?

- A. That the technology is not ready
- B. That automation is always risky
- C. Which specific decisions carry accountability or are unverifiable, and what automating them would risk
- D. That the budget does not allow it

**11.** A team will decide between two prompts using live traffic. What makes the result of that comparison trustworthy?

- A. Running the new prompt for a week and comparing against the previous week
- B. Random assignment between the two, a metric and duration fixed before the test starts, and enough traffic for the difference to be distinguishable from noise
- C. Choosing whichever prompt the team prefers after reading samples
- D. Running both and picking the one with the higher score on the first day

**12.** A team reports the solution has become worse, but nothing was deployed. What is the most likely explanation?

- A. The inputs or the surrounding usage changed
- B. The model degraded on its own
- C. The prompts wore out
- D. The evaluation was wrong originally

**13.** Prompts determine how a production system behaves. At present they live in a shared document that anyone can edit, changes are made in place whenever somebody notices a problem, and nobody can say which version was live last month. How should prompts of this kind be managed?

- A. Versioned, owned, reviewed, and evaluated on change, like code.
- B. Edited in place when someone notices a problem, so that fixes reach production without any delay.
- C. Kept in a shared document for easy editing, so that non-engineers are able to improve them directly.
- D. Frozen after launch, so that the behavior stakeholders accepted cannot drift away from them afterwards.

**14.** An organization asks how to measure whether Claude Code is worth the license cost. What should be measured?

- A. Number of tool invocations
- B. Change in the delivery outcomes the tooling was adopted to improve
- C. Number of users onboarded
- D. Hours spent in the tool

**15.** A requirement is a single call that retrieves from a knowledge base, calls two tools, and returns an answer, with no iteration and no planning. Which pattern fits?

- A. An autonomous agent, so it can decide how to answer
- B. An augmented single call: the model with retrieval and tools available, invoked once, with no loop to supervise
- C. A multi-agent system with a supervisor
- D. A fixed workflow of three sequential model calls

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Integration | Auditability is an architectural property covering tracing and inspectable controls. Model family (A), cost (B), and region (D) do not by themselves make behavior explicable |
| 2 | A | Integration | Coupling determines the cost of change, which is the architectural concern. Cost (B), accuracy (C), and latency (D) are not consequences of the coupling itself |
| 3 | D | Integration | Residency is satisfied by keeping the data within each boundary. A single deployment (A, B) moves data across it, and latency (C) does not address the rule |
| 4 | B | Solution Design and Architecture | An unbounded requirement cannot be designed against or verified, so it must be made concrete. Defaulting to maximum capability (A, C) spends without a target, and deferring (D) leaves the design unanchored |
| 5 | B | Solution Design and Architecture | Boundary failures between correct components point at the contract. Capability (A) and more components (C) do not define the interface, and retrying (D) hides it |
| 6 | D | Governance, Safety, and Risk Management | Retention creates obligations and risk, so purpose and duration must justify it. Treating retention as free of risk (A) is the error, and cost (B) and speed (C) are minor by comparison |
| 7 | A | Governance, Safety, and Risk Management | Independence is what catches confident error. Confidence (B) is not evidence, self-checking (C) is not independent, and two models can agree and both be wrong (D) |
| 8 | C | Evaluation, Testing, and Optimization | A headline rate is only meaningful alongside the shape and cost of the failures. Version (A), cost (B), and duration (D) do not describe the risk |
| 9 | D | Evaluation, Testing, and Optimization | A change to the thing that determines behavior invalidates prior measurement. Assuming compatibility (A) is unsafe, and monitoring (B) or reacting to complaints (C) detects after users are affected |
| 10 | C | Stakeholder Communication and Lifecycle Management | A specific, reasoned boundary is actionable and can be revisited. Generic claims about readiness (A) or risk (B) are not, and budget (D) is not the reason |
| 11 | B | Evaluation, Testing, and Optimization | Comparing consecutive periods confounds the change with everything else that moved; a result is only attributable with concurrent random assignment and a metric chosen in advance |
| 12 | A | Claude Models, Prompting, and Context Engineering | Behavior changes with what is fed to it, and distribution drift is the usual cause. Models do not degrade unprompted (B), prompts do not wear out (C), and the original evaluation is not the first suspect (D) |
| 13 | A | Claude Models, Prompting, and Context Engineering | Anything that determines production behavior needs the lifecycle of code. Ad hoc edits (B) and open documents (C) invite unreviewed change, and freezing (D) blocks improvement |
| 14 | B | Developer Productivity and Operational Enablement | Value is the outcome moved, not the activity generated. Invocations (A), onboarding (C), and time in tool (D) measure usage rather than benefit |
| 15 | B | Solution Design and Architecture | Retrieval and tools do not by themselves require a loop; where there is nothing to iterate on, the loop is cost and failure surface with no return |

## Interpreting your score

| Score | Reading |
| --- | --- |
| 13 to 15 | Comfortable. Review anything you missed and book the exam |
| 10 to 12 | Close. Work the domains where you lost points, then revisit the [study notes](notes.md) |
| 7 to 9 | More study needed. Return to the [study guide](README.md) and the prep courses before testing |
| 6 or fewer | Start from the blueprint and the official exam guide; you are not yet reading questions the way the exam intends |

This scale is a study aid, not a predictor. The real exam reports a scaled score from 100 to 1,000 with 720 to pass, and it draws from a much larger item pool.

Tally your misses by domain using the key above; two or more misses in one domain marks it as your next study target, exactly as the real score report's percent-correct breakdown would.

---

Written by the maintainer for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock 1](mock-exam-1.md) · [Mock 2](mock-exam-2.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
