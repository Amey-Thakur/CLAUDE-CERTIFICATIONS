# Mock exam 2: Associate – Foundations

A second timed practice exam in the official style, with fifteen questions that appear nowhere else in this repository. Take it after [mock exam 1](mock-exam-1.md) and the [practice questions](practice-questions.md), when you want a fresh measure rather than a review. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Flag anything you are unsure of and return to it. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** Claude returns a policy answer that matches your expectation exactly, with no citation. What does the match tell you?

- A. The answer is confirmed, since it agrees with your understanding
- B. The answer is probably correct but should be reworded
- C. Nothing about accuracy, because agreement with an expectation is not evidence
- D. The model has read the policy document

**2.** A colleague asks Claude to check its own earlier answer, and it confirms the answer. How much weight does the confirmation carry?

- A. None on its own, because the check is not independent of the thing being checked
- B. Substantial, because the model reviewed its own reasoning
- C. Substantial if the confirmation is detailed
- D. It depends on the model used

**3.** A report drafted with Claude contains one figure you cannot verify from any available source. What is the appropriate handling before circulation?

- A. Circulate it with a general disclaimer about AI assistance
- B. Keep the figure and mark it as an estimate
- C. Ask Claude to provide a source and keep whatever it returns
- D. Remove the figure and note that it could not be verified

**4.** A finance team is choosing which part of its monthly close to hand to Claude. The close involves agreeing the figures, writing commentary on the variances, deciding which variances warrant investigation, approving the journal entries, and signing off the reconciliation. Which is the strongest candidate to hand over?

- A. Approving the final journal entries, which is a judgment the team makes the same way every month against the same rules.
- B. Drafting the variance commentary from figures that have already been agreed, which is writing over inputs that are settled.
- C. Deciding which variances require investigation, which follows thresholds the team has already written down and agreed.
- D. Signing off the reconciliation, which is a check against figures that are already available in the system to compare.

**5.** A workflow produces good output but nobody uses it. What should be examined first?

- A. Whether the model should be upgraded
- B. Whether the output arrives where the work actually happens, in a form people can act on
- C. Whether the prompt is long enough
- D. Whether more people need training

**6.** A team wants to paste anonymized customer feedback into Claude for theme analysis. What remains a risk after names are removed?

- A. Nothing, since anonymization removes the risk entirely
- B. The model may store the text permanently
- C. Theme analysis is unreliable on anonymized data
- D. Free text can still identify people through specific details, so review before sending is still needed

**7.** A Claude-assisted reply is ready to go to a customer. The prompt was written by a junior colleague, the workflow was approved by the team's manager last quarter, and the model, asked to assess its own draft, reported no concerns with it. Who should decide whether the output is fit to send?

- A. The person accountable for the customer relationship, since accountability for the outcome rests with them either way.
- B. Whoever wrote the prompt, since they understand better than anyone what the output was meant to achieve.
- C. The model, if it is asked to assess its own output against the request that was originally given to it.
- D. Nobody further, since the workflow itself was reviewed and approved in advance for precisely this purpose.

**8.** A prompt works well until the input document is much longer than usual, when quality drops. What is the most likely explanation?

- A. The model became less capable
- B. The prompt is too short
- C. The relevant material is now competing with far more surrounding text
- D. Longer documents always produce worse output

**9.** You want the same analysis applied to fifty documents with consistent output. What matters most?

- A. Using the largest model available
- B. Processing the documents in one conversation
- C. Reviewing only a sample of the outputs
- D. Fixing the prompt and the required output structure, and applying both unchanged to every document

**10.** A task must return an answer within a second for an interactive interface, and the work is simple classification. What follows?

- A. Use the most capable model to be safe
- B. Batch the requests
- C. Use the smallest model that meets the accuracy requirement, since latency is the binding constraint
- D. Increase the context supplied

**11.** A team is choosing a model to classify support tickets into twelve internal categories. One candidate leads a published benchmark by several points, and the team also holds two thousand of its own labeled tickets. What is the correct reading of that published score when choosing for this task?

- A. It predicts performance on this task, since a model that leads a benchmark leads on work of a comparable kind.
- B. It is a general signal that does not substitute for evaluating the candidates on the team's own task and data.
- C. It is irrelevant, since a public benchmark has no bearing at all on a private classification problem like this.
- D. It determines the price the team should expect to pay, since benchmark position and cost per token move together.

**12.** Two teams keep separate copies of the same reference documents in their own projects. What is the main risk?

- A. The copies drift apart, and the two teams begin answering the same question differently
- B. Higher storage cost
- C. Slower responses
- D. The model becomes confused between projects

**13.** Someone is setting up a Project for a recurring compliance summary. The options being weighed are uploading every document the team owns, writing the longest instruction they can manage, adding documents as questions come up, and working out first what the task actually needs. What is the right first step?

- A. Decide what the task needs to know every time, and add only that, so the knowledge in the Project stays relevant to it.
- B. Upload every document the team owns, so that nothing the task might one day need is ever missing when it is wanted.
- C. Write the longest possible instruction, so that every eventuality the task runs into has been covered somewhere in advance.
- D. Add documents as questions come up, without review, so that the knowledge grows to match the demand actually seen.

**14.** A market assessment is due: it needs current external sources, a cost comparison computed from an internal spreadsheet, and a recommendation leadership can act on. How should the work be sequenced?

- A. Ask for the whole assessment in one request and revise what comes back
- B. Research with sources cited first, then compute the comparison from the file, then build the recommendation on both, checking each stage before the next
- C. Write the recommendation first, then find sources that support it
- D. Compute the comparison, then ask for a recommendation without the external research

**15.** Four pieces of work are waiting. Which one should not be delegated to Claude at all, even with review?

- A. Summarizing a long policy document for internal circulation
- B. Deciding which of two employees is selected for redundancy
- C. Drafting a first version of a customer apology
- D. Reformatting a report into the house template

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Output Evaluation and Quality Control | Agreement with what you already believed is the easiest error to miss, since nothing prompts a check. Neither confirmation (A), rewording (B), nor an assumption about retrieval (D) establishes that the claim is true |
| 2 | A | Output Evaluation and Quality Control | Self-review is not an independent source and cannot establish correctness. Detail (C) and model choice (D) do not make a self-check independent |
| 3 | D | Output Evaluation and Quality Control | An unverifiable claim should not be presented as fact, and a labeled gap is honest. A blanket disclaimer (A) does not address the specific figure, an unfounded estimate (B) misrepresents it, and a citation produced on demand (C) needs the same verification |
| 4 | B | Workflow Design and Integration | Drafting from agreed inputs is bounded and checkable. Approval (A), sign-off (D), and the decision about what to investigate (C) all carry accountability |
| 5 | B | Workflow Design and Integration | Adoption usually fails on fit with the existing process rather than on output quality. Model (A) and prompt length (C) address quality that is already acceptable, and training (D) treats a symptom |
| 6 | D | Responsible Use, Data Protection, and Governance | Removing names does not remove identifying detail from free text, which is why a review step remains. Treating anonymization as complete (A) is the error tested, and neither storage assumptions (B) nor reliability (C) is the governance issue here |
| 7 | A | Responsible Use, Data Protection, and Governance | Accountability for the outgoing communication decides the question. Prompt authorship (B) is incidental, self-assessment (C) is not independent, and prior approval of a workflow (D) does not review this instance |
| 8 | C | Task Definition and Prompting | Dilution across a much longer input is the usual cause of this pattern. The model has not changed (A), prompt length (B) is not the variable that changed, and length alone is not determinative (D) |
| 9 | D | Task Definition and Prompting | Consistency across a set comes from holding the instruction and the output shape constant. Model size (A) does not create consistency, one long conversation (B) invites drift, and sampling (C) is a review policy rather than a design |
| 10 | C | Capability, Model, and Context Selection | With a hard latency requirement and a simple task, the smallest sufficient model is the fit. The most capable model (A) spends latency for accuracy that is not needed, batching (B) breaks interactivity, and more context (D) adds cost and time |
| 11 | B | Capability, Model, and Context Selection | Benchmarks indicate general capability and cannot stand in for measurement on the actual task. Treating them as predictive (A) or irrelevant (C) are both wrong, and they do not set price (D) |
| 12 | A | Configuration and Knowledge Management | Duplicated knowledge diverges as each copy is maintained separately, producing inconsistent answers. Storage (B) and speed (C) are minor, and projects do not leak into one another (D) |
| 13 | A | Configuration and Knowledge Management | A deliberate, minimal base keeps retrieval sharp and is maintainable. Uploading everything (B) and accumulating without review (D) both dilute, and instruction length (C) is not the question |
| 14 | B | Workflow Design and Integration | Each stage is the input to the next and is checkable on its own; a recommendation written before its evidence cannot be audited against it |
| 15 | B | Responsible Use, Data Protection, and Governance | A decision affecting a person's employment is one the organization must own itself; the others are drafting and formatting tasks a reviewer can check |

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
