# Mock exam 1: Associate – Foundations

A timed practice exam in the official style. Unlike the [practice questions](practice-questions.md), the domains are hidden and the answers sit at the end, so this measures readiness rather than teaching. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Flag anything you are unsure of and return to it. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A colleague shares a Claude-drafted policy summary that reads well and cites three internal documents by name. What is the appropriate review step before it circulates to the whole department?

- A. Circulate it, since the named sources demonstrate grounding
- B. Ask Claude to double-check its own work and circulate if it agrees
- C. Confirm each named document exists and says what the summary claims
- D. Add a disclaimer that the summary was AI-generated and circulate

**2.** You need a first draft of a stakeholder update from a long project log. Which prompt is most likely to produce a usable draft on the first attempt?

- A. "Summarize this project log."
- B. "Write something good about this project log for my boss."
- C. "Summarize this project log. Be detailed and thorough and professional."
- D. "You are writing a weekly update for non-technical executives. From the log, produce: status in one line, three progress items, two risks with owners, and next week's focus. Keep it under 200 words."

**3.** A workflow drafts hundreds of routine appointment confirmations each day. Latency and cost dominate; the language is formulaic. Which choice fits?

- A. A fast, low-cost model, reserving a more capable one for exceptions
- B. The most capable model, for consistency
- C. Whichever model is newest
- D. Alternate between models to spread cost

**4.** Your team's Project answers questions from a product manual. Users report confident answers about a feature that was removed last quarter. What is the most likely cause?

- A. The model needs retraining
- B. The Project's knowledge still contains the outdated manual
- C. Users are asking the questions wrong
- D. The context window is too small

**5.** Legal asks you to analyze a spreadsheet of support tickets containing customer names and email addresses. Your organization prohibits sending personal data to external tools. What do you do?

- A. Upload it, since legal requested the analysis
- B. Upload it and ask Claude to disregard the personal columns
- C. Strip or pseudonymize the personal columns, then analyze what remains
- D. Tell legal the analysis is not possible

**6.** Claude produces a five-paragraph answer when you needed three bullet points, twice in a row. What is the most effective adjustment?

- A. Ask again and hope for variation
- B. Switch to a more capable model
- C. Manually reformat each response
- D. State the format explicitly, including the number of bullets and their maximum length

**7.** An analyst receives a long, fluent answer about a market, produced quickly and written in confident technical language. It reports a market share of thirty-four percent and attributes it to a named research firm. The analyst has to decide what to check before using any of it. Which is the strongest signal that a claim needs verification?

- A. The claim is a specific number, date, or citation that would matter if it turned out to be wrong.
- B. The answer is long, and length increases the number of places an error could be sitting unnoticed.
- C. The answer was produced quickly, which suggests less consideration went into each of its individual parts.
- D. The answer uses technical vocabulary, which can lend unwarranted authority to a claim nobody has checked.

**8.** A manager asks whether Claude can replace the team's weekly reporting process. That process pulls figures from two systems, writes commentary on them, checks the commentary against the previous week's, and is signed off by the department head before it circulates. What is the most useful response?

- A. Yes, since drafting and summarizing of exactly this kind is the work these tools are built to take on.
- B. A breakdown of which steps Claude can draft or summarize, which need human judgment or system access, and what the review step would be.
- C. No, since a report that goes to a department head needs human oversight from the first step through to the last.
- D. A recommendation to bring in a consultant who can assess the process before any part of it is automated.

**9.** You are configuring a Project that several colleagues will use for consistent client communications. What belongs in the Project instructions rather than in each individual prompt?

- A. The specific client's name for today's message
- B. Today's date
- C. The house tone, required disclaimers, and the standard structure of a client message
- D. The colleague's personal writing preferences

**10.** A summary Claude produced omits a material caveat that appears in the source document. What does this failure mode illustrate?

- A. Hallucination through fabricated detail
- B. A context window limit
- C. A prompt injection attack
- D. Omission, which requires reading the source rather than only reviewing the output

**11.** You need exact totals and a month-by-month variance from a 40,000-row sales export, and the figures will go into a board paper. Which approach fits?

- A. Paste a sample of the rows and ask for the totals
- B. Upload the file and have the analysis run as executed code, so the arithmetic is computed rather than inferred
- C. Ask for an estimate and note that it is approximate
- D. Split the file into ten prompts and add the answers up

**12.** Someone is deciding which of four tasks justifies setting up a Project with persistent instructions and knowledge rather than using a one-off chat. The four are looking up a synonym, checking a single fact, rewriting one email, and producing a monthly report. For which is a Project clearly the better choice?

- A. Asking for a synonym, where saved instructions would keep the register consistent with the choices made previously.
- B. A monthly report that follows the same structure and draws on the same reference documents every time it is produced.
- C. Checking a single fact, where attached knowledge gives the answer a source that can be pointed to afterwards.
- D. Rewriting one email, where instructions about tone would save describing the house style over again each time.

**13.** A Project used by the whole department is to be given the team's shared drive as a knowledge source. That drive also holds individual performance reviews. What should happen before the connection is made?

- A. Connect it and instruct Claude in the Project not to refer to performance reviews
- B. Narrow the connection to the folders the work needs, because everyone who can use the Project can reach whatever it is connected to
- C. Connect it and rely on members not asking about reviews
- D. Connect it, then remove any review that appears in an answer

**14.** You want Claude to help redesign a slow approval process rather than just speed up its current steps. Which prompt direction fits that goal?

- A. "Make our approval process faster."
- B. "Automate our approvals."
- C. "What do other companies do for approvals?"
- D. "Here are the current approval steps and where delays occur. Propose two redesigns: one that keeps the current structure and one that reorders or removes steps, with the tradeoffs of each."

**15.** Four requests arrive on the same morning: a prompt that needs restructuring, an output whose tone is wrong, a Project whose knowledge is out of date, and a proposal to connect Claude directly to the company's internal order database. Which most clearly calls for escalating to a technical colleague rather than handling it yourself?

- A. The proposal to connect Claude directly to the internal order database through an integration, which changes what the system can reach.
- B. The prompt that needs better structure, since a badly structured prompt is what produces unusable output in the first place.
- C. The output with the wrong tone, since tone is the first thing a customer notices in anything that is sent to them.
- D. The Project whose knowledge is out of date, since stale knowledge quietly produces confident answers that are wrong.

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Output Evaluation and Quality Control | Named sources can be fabricated; verification against the actual documents is the diligence step. Self-checking (B) is not independent evidence, and a disclaimer (D) does not make content correct |
| 2 | D | Task Definition and Prompting | Role, audience, explicit structure, and length constraints are what turn a vague request into a usable draft. Intensifiers like "detailed and thorough" (C) add no structure |
| 3 | A | Capability, Model, and Context Selection | Match the model tier to the work: fast and cheap for formulaic volume, capable for exceptions |
| 4 | B | Configuration and Knowledge Management | Project knowledge is maintained by you; stale documents produce confidently outdated answers |
| 5 | C | Responsible Use, Data Protection, and Governance | Make the task compliant, then do it. A requester's seniority does not override policy, and instructing the model to ignore data does not un-send it |
| 6 | D | Task Definition and Prompting | Format failures are fixed by stating the format, not by re-rolling or upgrading the model |
| 7 | A | Output Evaluation and Quality Control | Specific, consequential details are the highest-risk surface for fabrication. Length, speed, and vocabulary carry no accuracy signal |
| 8 | B | Workflow Design and Integration | The valued skill is a realistic division of labor with a review step, not a yes or a no |
| 9 | C | Configuration and Knowledge Management | Durable, shared conventions belong in instructions; per-message specifics belong in the prompt |
| 10 | D | Output Evaluation and Quality Control | Omission is as damaging as fabrication and is only visible if you read the source, not just the output |
| 11 | B | Capability, Model, and Context Selection | Exact arithmetic over a large file is what code execution is for; reading rows and inferring totals is the one thing a language model should not be trusted to do here |
| 12 | B | Workflow Design and Integration | Repeated work with stable context and structure is exactly what Projects are for |
| 13 | B | Responsible Use, Data Protection, and Governance | A knowledge source is reachable by every member of the Project, so the control is what you connect, not what you ask the model to avoid |
| 14 | D | Workflow Design and Integration | Process redesign requires giving Claude the current steps, the pain points, and asking for alternatives with tradeoffs |
| 15 | A | Responsible Use, Data Protection, and Governance | System integrations belong to the Developer and Architect scope; recognizing that boundary is an Associate competency |

## Interpreting your score

| Raw score | Reading |
| --- | --- |
| 13 to 15 | Comfortable. Review anything you missed and book the exam |
| 10 to 12 | Close. Work the domains where you lost points, then retake this and the [practice questions](practice-questions.md) |
| 7 to 9 | More study needed. Return to the [study guide](README.md), [notes](notes.md), and the prep courses before testing |
| 6 or fewer | Start from the blueprint and the official exam guide; you are not yet reading questions the way the exam intends |

This scale is a study aid, not a predictor. The real exam reports a scaled score from 100 to 1,000 with 720 to pass, and it draws from a much larger item pool.

Tally your misses by domain using the key above; two or more misses in one domain marks it as your next study target, exactly as the real score report's percent-correct breakdown would.

---

Written by the maintainer for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock 2](mock-exam-2.md) · [Mock 3](mock-exam-3.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
