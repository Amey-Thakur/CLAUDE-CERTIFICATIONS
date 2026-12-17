# Mock exam 2: Architect – Professional

A second timed practice exam in the official style, with fifteen questions that appear nowhere else in this repository. Take it after [mock exam 1](mock-exam-1.md) and the [practice questions](practice-questions.md), when you want a fresh measure rather than a review. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A client requires that inference run inside their own AWS account. What does this determine?

- A. The model family only
- B. That a data processing agreement is sufficient
- C. Deployment through Amazon Bedrock in the client's account and region
- D. That request logging must be disabled

**2.** An agent needs access to roughly two hundred internal operations. Declaring them all leaves little context for the task itself. What is the appropriate integration design?

- A. Declare all two hundred and accept the context cost
- B. Expose a small set of entry points that let the agent discover and then call what it needs, so the catalog is reachable without being resident
- C. Choose the fifty most useful and drop the rest
- D. Split the agent into twenty agents of ten operations each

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

**5.** A customer-facing solution depends on Claude for its primary function, and the business states that an outage must not stop the service entirely. What belongs in the design?

- A. A second provider configured identically
- B. A defined reduced mode: which functions continue without the model, what users are told, and how work that arrives meanwhile is held and resumed
- C. An alert to the on-call engineer
- D. Retries with a longer backoff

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

**8.** Output quality is poor on a subset of cases. How do you establish whether the prompt, the retrieved evidence, or the model choice is responsible?

- A. Change the model first, since that is the quickest thing to try
- B. Isolate each: give the same cases the evidence by hand, run the same prompt on a stronger model, and compare against the original, so one variable moves at a time
- C. Rewrite the prompt and see whether the subset improves
- D. Add the failing cases to the evaluation set and move on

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

**12.** A proposed change raises accuracy by four points. What else must the evaluation report before the change can be approved for production?

- A. How long the evaluation took to run
- B. What the change did to latency, cost, and the safety and security behaviors the solution is required to hold
- C. The number of cases in the set
- D. Which team proposed the change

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

**15.** Leadership asks whether the AI tooling rolled out to engineering has helped. What evidence answers that honestly?

- A. The number of engineers who have it enabled
- B. Outcome measures the team already tracks, such as time from opening to merge and change failure rate, compared before and after and read alongside how the tooling is actually used
- C. The number of requests sent to the model each week
- D. A survey asking engineers whether they like it

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Integration | Running inside the client's own cloud boundary is what the requirement describes. A contract (B) and logging settings (D) do not keep the data in the account, and the model family (A) is a separate choice |
| 2 | B | Integration | Progressive discovery keeps a large catalog available while only what is in use occupies context; pruning the catalog removes capability and sharding it multiplies coordination |
| 3 | D | Integration | A single integration point is where cross-cutting concerns are enforced and changed once. It does not change unit price (A), remove evaluation (B), or reduce latency (C) |
| 4 | B | Solution Design and Architecture | Complexity is paid for continuously, so it must be bought by a real requirement. Headroom (A), preference (C), and speculative flexibility (D) pay that cost without justification |
| 5 | B | Solution Design and Architecture | Continuity is a product decision expressed in the architecture: what still works, what the user sees, and what happens to work in flight |
| 6 | D | Solution Design and Architecture | Accountability determines what may be automated at all, and that boundary is an architectural decision. Test performance (A), budget (B), and unexamined requests (C) do not address responsibility |
| 7 | A | Evaluation, Testing, and Optimization | Readiness is a measured claim against a stated bar. A demonstration (B), consensus (C), and cost (D) do not establish whether it works |
| 8 | B | Evaluation, Testing, and Optimization | Three candidate causes need three controlled comparisons; changing one thing and observing the outcome cannot distinguish which of the others also contributed |
| 9 | D | Governance, Safety, and Risk Management | Audit and data protection are both real, and the design must serve the audit purpose without retaining more than warranted. Blanket action (A) or refusal (B) ignores one side, and an arbitrary split (C) is unjustified |
| 10 | C | Governance, Safety, and Risk Management | Deploying an automated decision means owning its outcomes. The provider (A) supplies a capability, individual authorship (B) does not transfer organizational responsibility, and automation does not remove accountability (D) |
| 11 | B | Stakeholder Communication and Lifecycle Management | A useful metric matches the decision and is honest about its limits. A bare accuracy figure (A) and a benchmark (D) can mislead, and refusing (C) fails the sponsor |
| 12 | B | Evaluation, Testing, and Optimization | Accuracy is one dimension of several the solution is accountable for, and a change that buys it by spending latency, cost or a safety property is not an improvement |
| 13 | A | Claude Models, Prompting, and Context Engineering | Different tasks have different requirements, and matching each keeps cost proportionate on evidence. Uniform choices (B, C, D) optimize for convenience rather than fit |
| 14 | B | Claude Models, Prompting, and Context Engineering | Context is scarce and its allocation drives quality, so it is designed. Filling it (A) dilutes, it matters beyond long documents (C), and enlarging it (D) does not fix allocation |
| 15 | B | Developer Productivity and Operational Enablement | Adoption and volume measure uptake, not benefit; the question is whether the work got better, which only outcome measures already in use can answer |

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
