# Mock exam 3: Associate – Foundations

The third and final timed practice exam, with fifteen more questions that appear nowhere else in this repository. Save it for the week you intend to book: taken cold, after the [first](mock-exam-1.md) and [second](mock-exam-2.md) mocks, it is the closest thing here to a readiness check. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Flag anything you are unsure of and return to it. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A summary cites a statistic that turns out to be correct. Does that validate the rest of the summary?

- A. Yes, one verified claim indicates the whole is reliable
- B. Yes, if the statistic was the hardest claim
- C. No, each material claim needs its own check
- D. Only if the source was named

**2.** Claude declines to answer part of a request and explains why. How should this be read?

- A. As information about a limit or a policy that is worth understanding before proceeding
- B. As a failure that should be worked around
- C. As a sign the prompt was too long
- D. As a reason to switch models

**3.** You need to know whether a long report supports a specific conclusion. What is the most reliable approach?

- A. Ask for a summary and read that
- B. Ask whether the report supports the conclusion
- C. Ask for a confidence score
- D. Ask for the passages that bear on the conclusion, then read those passages yourself

**4.** A manual process takes four hours and produces a document nobody reads. What should happen before automating it?

- A. Automate it, since four hours is significant
- B. Establish whether the document is needed at all
- C. Automate it and measure adoption afterwards
- D. Split it across more people

**5.** A team wants to bring Claude into its weekly client-reporting process, which has six steps of varying difficulty. One person proposes automating the whole thing at once and refining afterwards; another wants to begin with the hardest step, because that is where the most time would be saved. How should the introduction be sequenced?

- A. Automate the whole process, then refine it once there is something running end to end that the team can look at.
- B. Start with the step that is bounded and checkable, prove that it works, and then extend from there to the rest.
- C. Start with the hardest step, since that is where the greatest amount of time stands to be saved by the change.
- D. Let each person adopt it however they prefer, so that the approach which works best emerges from what people do.

**6.** A policy forbids sending customer data to external services. A colleague asks Claude to summarize a customer email. What applies?

- A. Nothing, because summarizing is not sending
- B. The policy only if the customer is named
- C. Nothing, because the output stays internal
- D. The policy, since the email is customer data

**7.** A colleague asks you to send a Claude-drafted account review to a client presented as entirely your own work. The draft is good, you edited it substantially, and the team has no written policy on disclosure either way. What is the correct response to the request?

- A. Decline to misrepresent it, and raise the disclosure question with whoever owns the client relationship.
- B. Comply, since what the client cares about is the quality of the review rather than how it came to be written.
- C. Comply, on the grounds that the draft was edited heavily enough that it now counts as your own work anyway.
- D. Comply, and record the decision internally so that there is a record of how the review was actually produced.

**8.** A prompt asks for a recommendation and gets a balanced discussion instead. What is the most likely cause?

- A. The model is incapable of recommending
- B. The temperature is too high
- C. The prompt did not state that a single recommendation with a reason was required
- D. The input was too short

**9.** A first draft of a technical summary is too dense for the board that will read it. Three attempts have asked for it to be clearer, then shorter, then in simpler words, and each moved it a little without fixing the problem. What is the most effective way to get output pitched at the right level?

- A. Ask for it to be clear, since clarity is the quality this draft is most obviously missing at the moment.
- B. Ask for a shorter response, since density tends to resolve itself once there is simply less material to get through.
- C. Ask for simpler words, since vocabulary is what puts a non-specialist reader off a summary of this kind.
- D. Name the audience and what they already know, so that the model has a level to pitch the writing at.

**10.** A colleague uses the largest model for every task including formatting. What should you point out?

- A. Nothing, capability is never wasted
- B. That the largest model is less accurate on simple tasks
- C. That matching the model to the work saves cost without losing anything on simple tasks
- D. That formatting should be done manually

**11.** A team's Claude-assisted workflow produces good answers that nobody uses. People paste in partial context because gathering the rest is tedious, and the output arrives in a chat window that nobody returns to at the point the work is actually done. When does the choice of interface matter more than the choice of model?

- A. Never, since it is the model that determines the quality of the outcome whatever happens to surround it.
- B. When the obstacle is how people supply context and act on output, rather than the quality of the answer itself.
- C. Only for very large teams, where the number of people involved makes the workflow itself the limiting factor.
- D. Only when cost is constrained, since the interface is what governs how many calls end up being made.

**12.** A Project's knowledge holds a pricing policy from March. The April revision is uploaded alongside it and the March file is left in place. Answers afterwards sometimes quote the old discount tiers and sometimes the new ones, with nothing to mark which is which. What is the risk of leaving the superseded version there?

- A. Both versions can be drawn on, producing answers that mix current and superseded material without flagging that they have.
- B. Storage cost, which grows with every superseded document that is never removed from the Project after it is replaced.
- C. Slower responses, because the model has more material to read through before it can answer anything at all.
- D. The Project will refuse to answer, because it cannot resolve the contradiction between the two files it holds.

**13.** Someone is deciding whether a document belongs in a Project's knowledge. It is long, it was created last week, and it is marked confidential. None of those three facts has settled the question for the team, who keep arriving at different answers. Which is the better test of whether something belongs there?

- A. Whether every conversation in the Project would benefit from having it available to draw on.
- B. Whether it is long enough that uploading it saves more effort than pasting the relevant part in would.
- C. Whether it was created recently, since the most recent material is the most likely to still be relevant.
- D. Whether it is confidential, since a Project keeps sensitive material together in one controlled place.

**14.** During a conversation about a sensitive HR matter, details were shared that should not persist. What is the right response?

- A. Nothing, since the conversation will eventually be archived
- B. Treat what persists as the issue: remove the stored details and keep sensitive matters out of a surface that retains them
- C. Ask Claude to forget the information
- D. Rename the conversation so it is harder to find

**15.** A two-step process hands Claude's drafted findings to a second team, who turn them into client slides. The second team keeps sending work back. What should be settled first?

- A. The model used for the drafting step
- B. What the handoff must contain for the second team to work from it without going back to the source
- C. How quickly the first step runs
- D. Whether both steps can be merged into one prompt

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Output Evaluation and Quality Control | Verification does not generalize from one claim to the others. Treating it as a proxy for the whole (A, B) is the error tested, and naming a source (D) does not verify the remaining claims |
| 2 | A | Output Evaluation and Quality Control | A refusal with a reason is a signal about the task, not an obstacle to route around. Working around it (B) ignores the reason, and neither prompt length (C) nor model choice (D) is indicated |
| 3 | D | Output Evaluation and Quality Control | Retrieving the evidence and reading it keeps the judgment with you. A summary (A) and a direct verdict (B) hand the judgment to the model, and a confidence score (C) is not evidence |
| 4 | B | Workflow Design and Integration | Automating unnecessary work makes waste faster. Proceeding regardless (A, C) skips the question, and redistributing it (D) does not address whether it is needed |
| 5 | B | Workflow Design and Integration | A bounded first step produces evidence and trust cheaply. Full automation first (A) risks everything at once, the hardest step (C) is the least likely to succeed early, and uncoordinated adoption (D) produces drift |
| 6 | D | Responsible Use, Data Protection, and Governance | Submitting the content is the act the policy governs. Framing it as summarizing (A) or by where the output goes (C) misreads the policy, and it is not limited to named individuals (B) |
| 7 | A | Responsible Use, Data Protection, and Governance | Actively misrepresenting provenance is the issue, and it belongs to the person accountable for the relationship. Editing (C) and internal records (D) do not make the representation true, and quality (B) is not the point |
| 8 | C | Task Definition and Prompting | Output shape follows the instruction, and no decision was requested. Incapability (A) is not the issue, and neither temperature (B) nor input length (D) determines whether a recommendation is given |
| 9 | D | Task Definition and Prompting | Naming the reader and their prior knowledge is what calibrates level. Clarity (A), length (B), and vocabulary (C) are consequences rather than the instruction |
| 10 | C | Capability, Model, and Context Selection | Fit-to-task is the principle, and simple work does not benefit from extra capability. Capability is not free (A), larger models are not less accurate on simple tasks (B), and manual work (D) is not the alternative |
| 11 | B | Capability, Model, and Context Selection | Where adoption or context-supply is the bottleneck, interface dominates. Treating the model as decisive (A) misses that, and neither team size (C) nor cost (D) defines the case |
| 12 | A | Configuration and Knowledge Management | Superseded material remains retrievable and contradicts the current version. Storage (B) and speed (C) are minor, and the project does not refuse (D) |
| 13 | A | Configuration and Knowledge Management | Recurrence across conversations is what distinguishes shared knowledge from prompt content. Length (B), recency (C), and sensitivity (D) are unrelated to that test |
| 14 | B | Responsible Use, Data Protection, and Governance | Retention is a property of the surface, not of an instruction; the fix is removing the stored data and choosing where such work happens |
| 15 | B | Workflow Design and Integration | Rework at a boundary is a specification problem: the two steps need an agreed definition of what a complete handoff is |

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
