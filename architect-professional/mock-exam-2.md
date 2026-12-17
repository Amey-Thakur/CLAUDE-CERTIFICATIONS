# Mock exam 2: Architect – Professional

A second timed practice exam in the official style, with fifteen questions that appear nowhere else in this repository. Take it after [mock exam 1](mock-exam-1.md) and the [practice questions](practice-questions.md), when you want a fresh measure rather than a review. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix follows the published blueprint to within one item in each domain. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A client requires that inference run inside their own AWS account. What does this determine?

- A. The model family only
- B. That a data processing agreement is sufficient
- C. Deployment through Amazon Bedrock in the client's account and region
- D. That request logging must be disabled

**2.** An enterprise standardized on Google Cloud wants identity and audit handled by existing controls. What follows?

- A. Deploy through Vertex AI so the platform's identity, billing, and audit apply
- B. Use the Claude API and rebuild the controls
- C. Use Bedrock for feature parity
- D. Let each team decide

**3.** Six teams each call the model directly, with their own key, retry logic, and logging format. A security review asks who can see which prompts, and nobody can answer in one place. An architect proposes routing all model traffic through a single internal service. What is the main architectural benefit?

- A. Lower token prices, since the traffic then arrives as one large account rather than as six smaller ones.
- B. It removes the need for evaluation, since one service can be tested once on behalf of all six teams at once.
- C. It guarantees lower latency, since the shared service sits closer to the model than the individual teams do.
- D. Authentication, rate limiting, logging, and routing are applied consistently in one place.

**4.** Two designs both satisfy the requirement; one is materially simpler. What decides?

- A. The more capable design, since headroom is valuable
- B. Whether any stated requirement needs the extra capability, against the ongoing cost of complexity
- C. Whichever the team prefers to build
- D. The one with more components, for flexibility

**5.** A required compliance control depends on the model behaving correctly. What is the correct judgment?

- A. Acceptable if measured accuracy is very high
- B. Not acceptable: a required control must be enforced deterministically outside the model
- C. Acceptable with a documented residual risk
- D. Acceptable if a larger model is used

**6.** A solution decides whether to decline a customer's insurance claim. The model performs well in testing, the budget would stretch to automating the decision outright, and the client has asked for it to be fully automatic. Where should the boundary of automation be drawn?

- A. Wherever the model performs well in testing, since measured performance is the best evidence the team has.
- B. As far as the budget allows, since the saving is the reason the project was commissioned in the first place.
- C. At whatever the client requests, since they own the process and carry its commercial risk themselves.
- D. Where accountability for the decision sits, keeping those decisions with a person.

**7.** A team wants to declare a solution production-ready. It has demonstrated well to stakeholders, the engineering team has signed off, and the cost model is complete. Nobody has yet written down what good enough means, or measured the solution against it. What must exist first?

- A. A defined success criterion and measured performance against representative data.
- B. A successful demonstration, which shows the solution working end to end on a realistic case.
- C. Sign-off from the engineering team, who understand the system better than anybody else involved does.
- D. A completed cost model, which establishes that the solution is affordable to run at the volumes expected.

**8.** An evaluation set contains only cases the system already handles. What is the effect?

- A. It provides a reliable quality measure
- B. It is fine if it is large
- C. It overstates performance and conceals the failures that matter
- D. It matters only in regulated contexts

**9.** Compliance asks that every prompt and response be logged for audit. The prompts contain customer records, and nobody on the team yet knows what retention, access control, or scope the audit actually calls for. How should the request be handled?

- A. Implement it as asked, since an audit requirement takes precedence over the other considerations in play.
- B. Decline, because logging prompts and responses concentrates sensitive material in a single store.
- C. Log responses but not prompts, since the prompts are where the customer records actually appear.
- D. Establish what the audit requires, because prompts and responses may contain personal or confidential data.

**10.** An automated workflow declines a loan application incorrectly, and the customer complains to the regulator. The prompt was written by one engineer, the model is a vendor's, and no person reviewed the decision before it was issued. Who is accountable for the outcome?

- A. The model provider, whose model produced the output on which the decision was ultimately based.
- B. The engineer who wrote the prompt, since the prompt is what determined how the model behaved here.
- C. The organization that deployed it.
- D. No one, because the decision was taken automatically rather than by any particular person.

**11.** A sponsor asks for one number that shows whether the solution is working. What is the right response?

- A. Give the headline accuracy figure
- B. Give the measure tied to the decision they face, and state what it does not cover
- C. Explain that this cannot be reduced to a number
- D. Give the model's benchmark score

**12.** A ten-user pilot is about to expand to two thousand users. What should the architect raise first?

- A. Which assumptions held at ten users and may not hold at two thousand
- B. License cost
- C. Whether a larger model is needed
- D. The training rollout plan

**13.** A solution contains four distinct tasks: a short classification, a long-document summary, a single-field extraction, and a multi-step plan. The team is deciding what model each should use, and the proposals run from one model everywhere to the largest available everywhere. How should the choice be made?

- A. Match each task to the smallest model meeting its requirement, and evaluate the choices that result.
- B. One model everywhere, for the simplicity of having a single thing to configure, monitor, and reason about.
- C. The largest model everywhere, so that no task is ever limited by the capability available to it.
- D. The newest model everywhere, since the most recent release is the natural starting point for new work.

**14.** A production design has a long system prompt, retrieved documents of varying length, and an agent's accumulating working state, all competing for the same window. Someone suggests simply moving to a model with a larger window whenever quality drops. How should the context window be treated?

- A. As capacity to fill as completely as possible, since an unused window is headroom going to waste.
- B. As a budget allocated deliberately between instructions, retrieved material, and working state.
- C. As a concern only for long documents, which are the only inputs large enough to put it under strain.
- D. As a setting to increase whenever quality drops, since more room allows more context to be supplied.

**15.** An organization wants consistent Claude Code practice across dozens of repositories. What is most durable?

- A. A policy document circulated once
- B. A single training session
- C. Committed project memory and shared skills in each repository, reviewed like code
- D. Requiring approval for every use

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Integration | Running inside the client's own cloud boundary is what the requirement describes. A contract (B) and logging settings (D) do not keep the data in the account, and the model family (A) is a separate choice |
| 2 | A | Integration | Aligning with the governed platform makes existing controls apply without duplication. Rebuilding (B) drifts, a different cloud (C) creates a second control plane, and per-team choice (D) removes governance |
| 3 | D | Integration | A single integration point is where cross-cutting concerns are enforced and changed once. It does not change unit price (A), remove evaluation (B), or reduce latency (C) |
| 4 | B | Solution Design and Architecture | Complexity is paid for continuously, so it must be bought by a real requirement. Headroom (A), preference (C), and speculative flexibility (D) pay that cost without justification |
| 5 | B | Solution Design and Architecture | A control that must hold needs a guarantee, which probabilistic behavior cannot supply. High accuracy (A), documentation (C), and model size (D) do not convert a tendency into a guarantee |
| 6 | D | Solution Design and Architecture | Accountability determines what may be automated at all, and that boundary is an architectural decision. Test performance (A), budget (B), and unexamined requests (C) do not address responsibility |
| 7 | A | Evaluation, Testing, and Optimization | Readiness is a measured claim against a stated bar. A demonstration (B), consensus (C), and cost (D) do not establish whether it works |
| 8 | C | Evaluation, Testing, and Optimization | An unrepresentative sample measures the wrong distribution, and size does not correct bias. It is not reliable (A), scale does not fix it (B), and the problem is general (D) |
| 9 | D | Governance, Safety, and Risk Management | Audit and data protection are both real, and the design must serve the audit purpose without retaining more than warranted. Blanket action (A) or refusal (B) ignores one side, and an arbitrary split (C) is unjustified |
| 10 | C | Governance, Safety, and Risk Management | Deploying an automated decision means owning its outcomes. The provider (A) supplies a capability, individual authorship (B) does not transfer organizational responsibility, and automation does not remove accountability (D) |
| 11 | B | Stakeholder Communication and Lifecycle Management | A useful metric matches the decision and is honest about its limits. A bare accuracy figure (A) and a benchmark (D) can mislead, and refusing (C) fails the sponsor |
| 12 | A | Stakeholder Communication and Lifecycle Management | Scale invalidates assumptions about inputs, support, and edge cases, and surfacing those is the architect's contribution. Cost (B), model size (C), and training (D) follow from knowing what breaks |
| 13 | A | Claude Models, Prompting, and Context Engineering | Different tasks have different requirements, and matching each keeps cost proportionate on evidence. Uniform choices (B, C, D) optimize for convenience rather than fit |
| 14 | B | Claude Models, Prompting, and Context Engineering | Context is scarce and its allocation drives quality, so it is designed. Filling it (A) dilutes, it matters beyond long documents (C), and enlarging it (D) does not fix allocation |
| 15 | C | Developer Productivity and Operational Enablement | Conventions persist when they live in the repository and are reviewed with the work. Policies (A) and training (B) fade, and per-use approval (D) adds friction without conveying practice |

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

Written by the maintainer for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock 1](mock-exam-1.md) · [Mock 3](mock-exam-3.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
