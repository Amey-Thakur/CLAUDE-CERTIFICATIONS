# Mock exam 3: Architect – Foundations

The third and final timed practice exam, with fifteen more questions that appear nowhere else in this repository. Save it for the week you intend to book: taken cold, after the [first](mock-exam-1.md) and [second](mock-exam-2.md) mocks, it is the closest thing here to a readiness check. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 30 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 60 items in 120 minutes, which is 120 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. The real exam presents 4 scenarios drawn from the published 6; this mock samples across all of them. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** An agentic design calls the same expensive tool repeatedly with identical arguments. What does this indicate?

- A. Healthy retry behavior
- B. The tool is too fast
- C. The agent is not retaining or reusing the result, which points at the state design
- D. The model is too capable

**2.** An architect is splitting a compliance review agent. One line of work reads the full policy corpus; the other drafts customer-facing wording. Both currently run in one context, and the drafts have started quoting internal policy language verbatim. What determines whether two lines of work belong in separate subagents?

- A. Whether each needs context the other would pollute, since isolation is the thing a separate context actually buys.
- B. Their combined length, since two lines of work that together exceed the window have to be separated whatever else is true of them.
- C. Whether they use different tools, since a subagent is the unit at which a tool surface can be narrowed to what the work needs.
- D. Whether they can run in parallel, since the point of a subagent is the wall-clock time saved by running two things at once.

**3.** An operations agent closes expense reports autonomously, including issuing reimbursements. Finance accepts that some decisions will be wrong and wants the design to make a wrong one cheap rather than rare. Which design most reduces the cost of a wrong autonomous decision?

- A. Moving to a larger model, so that the rate of wrong decisions falls and the aggregate cost of error falls with it.
- B. Writing a longer prompt that enumerates the cases the agent has previously got wrong, so each one is explicitly covered.
- C. Giving the agent more tools, so it has a way to gather the evidence it needs before committing to a decision.
- D. Making the action reversible, or gating it behind confirmation, so that a wrong decision can be undone or is caught before it takes effect.

**4.** A CLAUDE.md has grown to several thousand lines. What is the likely effect?

- A. Better results, because more context is available
- B. The instructions that matter compete with material that no longer applies
- C. No effect, since it is read once
- D. Faster responses

**5.** An engineer proposes committing a skill to the team repository. It is thorough, written by the team's most senior developer, and covers edge cases the team has not yet encountered. Reviewers are unsure what the bar for a shared skill should be. What should be true of it before it is committed?

- A. It is long enough to be useful, since a skill too thin to cover the task will be abandoned the first time it falls short.
- B. It encodes a procedure the team genuinely repeats, and it is reviewable, so its value is real and its correctness can be checked by someone else.
- C. It is written by the most senior engineer available, since a shared skill carries that person's judgment to everyone who invokes it.
- D. It covers every edge case the team can foresee, so no one has to fall back to doing the task by hand partway through.

**6.** A team keeps its Claude Code conventions in each developer's local configuration. New joiners get different behavior from the same prompts, a convention changed in April is still applied by two machines, and the CI job that runs Claude Code headlessly follows none of them. Why is committed configuration preferable for team conventions?

- A. It is faster to load, since the file sits beside the code rather than being read from each developer's own machine.
- B. It uses less context, since one shared file replaces the several that individual developers would each maintain.
- C. It cannot be overridden, so a convention the team has agreed is applied uniformly and no local setting can defeat it.
- D. It is versioned, reviewed, and applies to everyone including automation, so a convention changes once and takes effect everywhere.

**7.** A schema-validated response fails validation once in every few hundred calls. What is the correct handling?

- A. Define a fallback path: retry, then fail explicitly rather than passing invalid data on
- B. Ignore it, since the rate is low
- C. Disable validation to avoid the failures
- D. Increase the output token limit

**8.** A pipeline asks Claude for a structured record, passes it to an enrichment step, then writes it to a warehouse. Validation currently happens at the warehouse. A field that arrives as a string where a number is expected now surfaces as a failed load hours later, with the enrichment already written and the original response discarded. What is the advantage of validating at the boundary instead?

- A. It is cheaper, since one validation at the point of receipt replaces the repeated checks each later step would otherwise perform.
- B. It removes the need for a schema, since the shape is established by the check at the boundary rather than declared up front.
- C. The failure is caught where it can still be retried or rejected, before it contaminates the steps that run after it.
- D. It improves the model's accuracy, since a response checked immediately can be corrected while the request is still in flight.

**9.** A structured extraction must record where in the source each value came from. What does this require?

- A. A larger model
- B. A longer prompt
- C. A second extraction pass
- D. The schema to include a provenance field the model must populate

**10.** Two tools do nearly the same thing with different names. What is the architectural fault?

- A. Duplication of code
- B. Higher latency
- C. The model has no reliable basis for choosing between them
- D. Increased token cost

**11.** An agent calls a tool with a date range the backing service cannot serve, because the range predates the data. The tool currently returns the nearest range it does hold. The agent presents those figures as the answer, and no one downstream can tell the range was changed. What should a tool do when given arguments it cannot satisfy?

- A. Return the closest result it can produce, so the agent has something to work with rather than nothing at all.
- B. Return a clear error stating what was wrong with the arguments, so the model can correct the call rather than build on a substituted answer.
- C. Return an empty result, so the agent sees that nothing matched and can decide for itself how to proceed.
- D. Raise an exception that terminates the run, so an unsatisfiable call cannot produce a misleading answer under any circumstances.

**12.** An MCP tool exposes a write operation that the use case never needs. What should happen?

- A. Remove it, because unused authority is unnecessary risk
- B. Leave it, since it may be useful later
- C. Document that it should not be used
- D. Rename it to discourage use

**13.** An agent has been running for forty minutes against a large migration. The operator wants to know the earliest point at which to intervene, before the run produces work that has to be thrown away. Cost and duration are both climbing, and one tool call has already failed and been retried. What is the earliest reliable signal that context management has failed?

- A. The agent begins repeating work it has already done, or contradicting decisions it made earlier in the run.
- B. The run takes longer than the team expected when they scoped it, measured against comparable migrations.
- C. Token cost rises above the budget set for the run, which is the first quantity an operator sees move.
- D. A tool returns an error, which is the first point at which the run visibly departs from its intended path.

**14.** An agent is asked to triage an inbox and stops when it runs out of messages, reporting success. Half the messages were left unanswered because a tool was failing silently, and nothing in the run distinguished that outcome from a clean finish. Why is a defined success criterion necessary for a reliable agentic system?

- A. It reduces token cost, because an agent with a clear target stops at the point the work is done instead of continuing to explore.
- B. Without it there is no way to tell completion from failure, so the system cannot stop correctly or be measured against what it was asked to do.
- C. It makes the prompt shorter, because a stated criterion replaces the instructions that would otherwise describe when to stop.
- D. It is required by the platform, which will not run an agent loop that has no terminating condition declared on it.

**15.** An operator wants to try two different remediation plans from the same point in a long-running agent session, and compare where each ends up, without running the first forty minutes again. What does the architecture need to support?

- A. Two agents started from the beginning with different prompts
- B. Forking the session: branching from a saved state so each branch continues from the same history independently
- C. Undoing the agent's last few steps and retrying
- D. A longer context window so both plans fit in one session

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Agentic Architecture & Orchestration | Repeating an identical call means the prior result is not available to the agent, which is a state problem. It is not retry behavior (A), and neither tool speed (B) nor capability (D) explains it |
| 2 | A | Agentic Architecture & Orchestration | Context isolation is the reason subagents exist. Length (B), tool difference (C), and parallelism (D) can all be handled within one context |
| 3 | D | Agentic Architecture & Orchestration | Reversibility and gating bound the consequence, which is what the risk is. Capability (A), prompt length (B), and tools (C) affect the chance of error rather than its cost |
| 4 | B | Claude Code Configuration & Workflows | Project memory is context and dilutes like any other. More is not automatically better (A), it is not free (C), and it does not speed anything up (D) |
| 5 | B | Claude Code Configuration & Workflows | A shared skill is justified by genuine repetition and must be reviewable like code. Length (A), authorship (C), and exhaustiveness (D) do not establish that |
| 6 | D | Claude Code Configuration & Workflows | Shared, reviewed, versioned context is what makes a convention hold across people and CI. Speed (A) and context size (B) are not the reason, and it can still be overridden locally (C) |
| 7 | A | Prompt Engineering & Structured Output | A rare failure still needs a defined path, and silently passing invalid data is the outcome to prevent. Ignoring it (B) and disabling validation (C) do exactly that, and the token limit (D) is not the cause |
| 8 | C | Prompt Engineering & Structured Output | Catching at the boundary contains the fault. It is not primarily a cost question (A), the schema is what makes it possible (B), and it does not change the model's accuracy (D) |
| 9 | D | Prompt Engineering & Structured Output | Anything the output must carry has to be part of the declared shape. Model size (A) and prompt length (B) do not create a field, and a second pass (C) is unnecessary if the schema asks for it |
| 10 | C | Tool Design & MCP Integration | Ambiguity at the point of selection is the fault, because the model chooses from descriptions. Code duplication (A), latency (B), and cost (D) are secondary consequences |
| 11 | B | Tool Design & MCP Integration | An informative error keeps the model able to adapt. A closest-guess (A) and an empty result (C) are silently wrong, and terminating (D) discards a recoverable run |
| 12 | A | Tool Design & MCP Integration | Authority that is not needed should not be granted. Retaining it for possible future use (B), documenting (C), or renaming (D) all leave the capability reachable |
| 13 | A | Context Management & Reliability | Repetition and self-contradiction are the behavioral signature of lost state. Duration (B) and cost (C) rise for many reasons, and a tool error (D) is unrelated |
| 14 | B | Context Management & Reliability | Termination and measurement both depend on a definition of done. Cost (A), prompt length (C), and platform requirements (D) are not the reason |
| 15 | B | Agentic Architecture & Orchestration | Comparing alternatives from a shared history is what forking a saved session state provides; restarting discards the work and undoing cannot give you both branches |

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
