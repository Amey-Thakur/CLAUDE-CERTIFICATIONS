# Practice questions: Architect – Foundations

Fifty original practice questions written for this repository against the public [exam blueprint](README.md#skills-measured), framed inside the [six published scenarios](README.md#the-six-exam-scenarios) the way the real exam frames its items. They are unofficial practice aids, not items from the live exam, which is covered by a non-disclosure agreement. For unlimited practice, use [Practice with Claude](../guide/practice.md) or the repository's built-in exam coach skill.

**1. Customer Support Resolution Agent: Agentic Architecture & Orchestration.** Your support agent resolves most tickets but sometimes loops indefinitely, re-calling lookup_order on the same order. What is the correct structural fix?

- A. Raise max_tokens so the loop has room to finish
- B. Remove the lookup_order tool
- C. Add explicit loop-termination conditions: cap tool iterations, detect repeated identical calls, and route to escalate_to_human when progress stalls
- D. Lower the temperature

<details><summary>Answer and rationale</summary>

**C.** Agent loops need engineered termination: iteration budgets, repeated-call detection, and an escalation path when the agent cannot progress. Token budget (A) delays the symptom, removing a needed tool (B) breaks resolution, and temperature (D) does not bound iteration.

</details>

**2. Customer Support Resolution Agent: Tool Design & MCP Integration.** process_refund currently accepts any amount. Support policy caps agent-initiated refunds at $200; larger refunds need a human. Where does that rule belong?

- A. In the system prompt, phrased firmly
- B. In the model's reasoning, since it reads the policy
- C. In quarterly staff training
- D. Enforced in the tool layer: the tool rejects amounts over the cap with a structured error, and a hook or the tool itself routes larger cases to escalation

<details><summary>Answer and rationale</summary>

**D.** Hard policy limits are enforced deterministically at the tool boundary, not requested of the model. Prompt phrasing (A) and model reasoning (B) are probabilistic where the requirement is absolute, and training (C) does not constrain the agent at all.

</details>

**3. Multi-Agent Research System: Agentic Architecture & Orchestration.** Your coordinator delegates to search, analysis, and report subagents. Final reports cite sources that do not support their claims, though each subagent behaves sensibly alone. What is the most likely architectural cause?

- A. Provenance is lost at handoffs: findings and their sources are not passed together in a structured form, so the report writer pairs claims with citations by guesswork
- B. The report subagent's model is too small
- C. The web is unreliable
- D. Too many subagents are running in parallel

<details><summary>Answer and rationale</summary>

**A.** In multi-agent pipelines, provenance survives only if the handoff format carries claim and source together. That failure mode produces exactly this symptom while every stage looks locally fine. Model size (B), source quality (C), and parallelism (D) do not explain correct facts paired with wrong citations.

</details>

**4. Multi-Agent Research System: Context Management & Reliability.** The analysis subagent returns 30,000-token document dumps to the coordinator, which then fails on context limits. What is the right fix?

- A. Give the coordinator a bigger context window
- B. Have subagents return structured extracts, findings with citations and confidence, while full documents stay in the subagent's context or a scratchpad file
- C. Have the coordinator drop the oldest messages silently
- D. Run the analysis twice and keep the shorter answer

<details><summary>Answer and rationale</summary>

**B.** Context isolation is the point of subagent delegation: raw bulk stays at the edge, distilled results travel. A larger window (A) postpones the failure, silent dropping (C) loses arbitrary information, and rerunning (D) changes nothing structural.

</details>

**5. Code Generation with Claude Code: Claude Code Configuration & Workflows.** Your monorepo has frontend and backend directories with different conventions, and one team-wide rule about commit style. Where does each piece of configuration belong?

- A. Everything in one root CLAUDE.md
- B. Each engineer's personal user-level CLAUDE.md
- C. The commit rule in the project-level CLAUDE.md; the per-area conventions in path-scoped rules under .claude/rules/ that load only when matching files are touched
- D. A wiki page linked from the README

<details><summary>Answer and rationale</summary>

**C.** The hierarchy exists for exactly this: shared rules at project scope, conditional conventions path-scoped so context is spent only where relevant. One root file (A) loads everything everywhere, personal files (B) diverge per engineer, and a wiki (D) never reaches the model.

</details>

**6. Claude Code for Continuous Integration: Claude Code Configuration & Workflows.** Your CI job runs Claude Code to review pull requests, and the pipeline must parse the results mechanically. Which invocation is correct?

- A. Interactive mode with a human copying the output into CI
- B. Plan mode, which is safer for automation
- C. A shell script that greps the human-readable transcript
- D. Non-interactive mode with -p, with --output-format json and a schema so the review arrives as machine-readable, validated output

<details><summary>Answer and rationale</summary>

**D.** Headless CI use is what -p with JSON output and a schema is for: deterministic invocation, parseable results. A human in the loop (A) is not CI, plan mode (B) is a review gate for interactive work rather than an output format, and grepping prose (C) breaks on the first wording change.

</details>

**7. Claude Code for Continuous Integration: Prompt Engineering & Structured Output.** The automated reviewer flags dozens of trivial style nits per pull request, and engineers have started ignoring it. Which change addresses the false-positive problem the way the blueprint suggests?

- A. Define explicit review criteria in the prompt: what to flag, what to ignore, and a severity bar, with a few worked examples of in-scope and out-of-scope findings
- B. Run the review twice and post only findings that appear both times
- C. Cap the reviewer at three findings per pull request
- D. Route all findings to a channel nobody reads

<details><summary>Answer and rationale</summary>

**A.** Precision comes from explicit criteria and few-shot examples that draw the boundary between signal and noise. Double-running (B) filters randomness but not systematic nit-picking, an arbitrary cap (C) drops real findings on bad days, and (D) is surrender.

</details>

**8. Structured Data Extraction: Prompt Engineering & Structured Output.** Invoices sometimes lack a purchase-order number, and your extraction schema must handle that honestly while catching real misses. What is the right schema design?

- A. Make every field required so nothing is missed
- B. Make purchase_order nullable, so absence is recorded as null, and validate that it is present whenever the document type requires it
- C. Make everything optional to avoid validation errors
- D. Have the model invent a plausible number when one is missing

<details><summary>Answer and rationale</summary>

**B.** Schema design encodes reality: genuinely optional data is nullable, and conditional requirements are validated downstream. All-required (A) forces fabrication or failure on legitimate documents, all-optional (C) blinds you to true misses, and invention (D) is data corruption.

</details>

**9. Structured Data Extraction: Context Management & Reliability.** Your pipeline reports 98% field accuracy, measured on the documents the schema validated cleanly. An auditor calls the number misleading. Why?

- A. Accuracy should be measured only on the hardest documents
- B. 98% is below industry standard
- C. Validation-clean documents are a biased sample: the honest measure comes from a labeled sample drawn across all documents, including ones that failed or barely passed validation
- D. Field accuracy is not a real metric

<details><summary>Answer and rationale</summary>

**C.** Measuring only where the system already succeeded inflates the estimate; calibration requires a labeled sample representative of the full input stream. Hardest-only (A) biases in the opposite direction, the standard claim (B) is invented, and (D) is false.

</details>

**10. Developer Productivity with Claude: Tool Design & MCP Integration.** Your codebase-exploration agent has get_file_contents, read_source, and fetch_file tools that all read files, and it frequently picks poorly among them. What is the correct fix?

- A. Add a fourth, better file-reading tool
- B. Fine-tune the model on the tool list
- C. Randomize which tool the harness dispatches
- D. Consolidate to one file-reading tool, or give the survivors sharply differentiated descriptions that state exactly when each applies

<details><summary>Answer and rationale</summary>

**D.** Tool selection runs on descriptions; overlapping tools with vague descriptions produce dithering. Consolidation or sharp differentiation is the documented cure. Adding overlap (A) worsens it, fine-tuning (B) is disproportionate, and randomization (C) institutionalizes the confusion.

</details>

**11. Agentic Architecture & Orchestration.** A support workflow resolves tickets by looking up an account, checking entitlement, and drafting a reply, always in that order. Which architecture is correct?

- A. A deterministic pipeline that calls the model at each defined step
- B. A single agent that decides each step at runtime
- C. Three agents that negotiate the order between them
- D. One prompt containing all three steps

<details><summary>Answer and rationale</summary>

**A.** A known, fixed sequence should be encoded rather than rediscovered on every run, which makes it cheaper, faster, and testable step by step. Runtime decisions (B, C) add nondeterminism for no gain, and one prompt (D) removes the checkpoints between steps.

</details>

**12. Multi-Agent Research System: Agentic Architecture & Orchestration.** Your research system runs one agent that reads regulatory filings and drafts client summaries in the same context. The drafts have begun borrowing the filings' legal phrasing, and the agent re-reads filings it has already summarized. An engineer proposes splitting the work across subagents. What is the strongest justification for doing so?

- A. The task has many steps, and a step count this high is more than any single agent should be asked to carry in one context.
- B. Separate lines of work each need their own context, and mixing them degrades both, which is the isolation a subagent provides.
- C. Subagents are faster than a single agent, because the work is spread across several contexts that advance at the same time.
- D. The output must be assembled from several sections, and a subagent can own each section of the document that is finally produced.

<details><summary>Answer and rationale</summary>

**B.** Subagents exist to isolate context, so the case for them is contamination between concerns rather than volume. Step count (A) and sectioned output (D) describe a workflow, which is a different shape, and delegation usually adds latency rather than removing it (C).

</details>

**13. Agentic Architecture & Orchestration.** An agent loops between two tools without converging. What is the most appropriate first control?

- A. Increase the context window so it can see more history
- B. Switch to a larger model
- C. Impose a step ceiling and define the terminating condition explicitly
- D. Remove one of the two tools

<details><summary>Answer and rationale</summary>

**C.** Non-termination is bounded by an explicit stop condition and a hard ceiling, which contains cost and makes the failure visible. More context (A) and a larger model (B) do not guarantee convergence, and removing a tool (D) may break the task.

</details>

**14. Developer Productivity with Claude: Agentic Architecture & Orchestration.** Four designs are proposed for an agent that manages developer environments. One calls two different models, one returns structured output, one runs for several minutes at a time, and one deletes and recreates a developer's workspace without pausing for confirmation. Which property most increases the operational risk of the design?

- A. It calls more than one model, so a change in either one alters the behavior of the run as a whole.
- B. It produces structured output, which commits the agent to a shape it may turn out not to be able to fill.
- C. It runs longer than a minute, which widens the window in which something can go wrong before anyone notices.
- D. It takes irreversible actions without a checkpoint, so a wrong decision cannot be undone once the agent has made it.

<details><summary>Answer and rationale</summary>

**D.** Reversibility governs the cost of being wrong, which is the dominant risk in autonomous execution. Multiple models (A), structure (B), and duration (C) affect cost and complexity rather than blast radius.

</details>

**15. Developer Productivity with Claude: Agentic Architecture & Orchestration.** An agent provisioning cloud resources reaches a step whose result it cannot check: the billing API returns no confirmation that a quota increase was applied, and the next step assumes that it was. The team has to decide what the agent does at that point. How should it handle a step whose result it cannot verify?

- A. Surface the unverifiable step for human confirmation before acting on it, since an unchecked result is where judgment is needed.
- B. Proceed, since the model is usually right and stopping at every uncertain step would make the agent too slow to be useful.
- C. Retry the step until two runs agree, treating agreement between attempts as evidence that the result is correct.
- D. Log the step and continue, so the run completes and the uncertainty is available afterwards for someone to review.

<details><summary>Answer and rationale</summary>

**A.** An unverifiable result is exactly where human judgment belongs, before it is acted upon. Assuming correctness (B) and logging without stopping (D) both act on unchecked output, and agreement across runs (C) establishes consistency rather than truth.

</details>

**16. Agentic Architecture & Orchestration.** A team proposes an agent for a task where every input is well formed and every rule is known. What should the architect recommend?

- A. An agent, for future flexibility
- B. A deterministic implementation, reserving model calls for the genuinely ambiguous parts
- C. An agent with a low step limit
- D. A multi-agent design for separation of concerns

<details><summary>Answer and rationale</summary>

**B.** Known rules over well-formed input are code, and using a model there buys nondeterminism at a price. Speculative flexibility (A), a constrained agent (C), and multiple agents (D) all keep the cost without the need.

</details>

**17. Claude Code for Continuous Integration: Agentic Architecture & Orchestration.** A headless Claude Code job in CI failed on one pull request last week and has not failed since. The team has the job's exit status and the diff it finally produced, and no way to tell which step went wrong. They are choosing among four changes before the next failure. Which most improves the job's debuggability in production?

- A. Reducing the number of tools the job may call, so that there are fewer paths a given run can take through the work.
- B. Using a single model for every step, so that the run's behavior stays consistent from one step to the next.
- C. Recording the inputs, tool calls, and outputs of each step as a trace, so that a run can be reconstructed after it has finished.
- D. Increasing the step limit, so that a run cut short before its conclusion has the room it needs to reach one.

<details><summary>Answer and rationale</summary>

**C.** A per-step trace is what makes a nondeterministic run reconstructable after the fact. Fewer tools (A) and one model (B) simplify without explaining, and a higher ceiling (D) makes failures longer rather than clearer.

</details>

**18. Code Generation with Claude Code: Claude Code Configuration & Workflows.** A repository has conventions that apply to everyone who works in it: where tests live, how errors are wrapped, and which dependencies may be added. Each developer has told Claude Code these rules in their own words, and code review keeps surfacing the differences between them. Where should the conventions be recorded?

- A. In each developer's personal settings, so that the rules travel with the person who took the trouble to configure them.
- B. In the pull request template, so that they are in front of the author at the moment the work is submitted for review.
- C. In a pinned chat message, so that the team can find them quickly and revise them without any process overhead.
- D. In a CLAUDE.md committed to the repository, so that they are versioned, reviewable, and read as working context by everyone.

<details><summary>Answer and rationale</summary>

**D.** Committed project memory is versioned, reviewable, and shared, which is what a team convention requires. Personal settings (A) do not propagate, and templates (B) and messages (C) are not read as working context.

</details>

**19. Claude Code for Continuous Integration: Claude Code Configuration & Workflows.** A team is deciding which of its tasks to move into a headless Claude Code job. The job will run on every pull request with nobody watching it, and its result will be reported to the author as a pass or a failure with no one available to interpret it. What distinguishes work that suits headless mode?

- A. It is well defined and repeatable, so it can run unattended and its result needs no interpretation by the person who receives it.
- B. It is complex and needs close supervision, which is precisely why automating it saves the most human attention per run.
- C. It requires many tools, so the work benefits from the broad tool access a headless run can be granted without review.
- D. It produces a long output, which is easier to read in a CI log than in the scroll of an interactive session.

<details><summary>Answer and rationale</summary>

**A.** Headless execution suits bounded, repeatable work where no one is watching. Supervision (B) argues for interactive use, and tool count (C) and output length (D) do not determine suitability.

</details>

**20. Claude Code Configuration & Workflows.** A skill and a subagent could both address a need. What decides between them?

- A. Skills are always preferable
- B. Whether the need is reusable know-how or an isolated line of work with its own context
- C. Whether the task is long
- D. Whether the repository already has a CLAUDE.md

<details><summary>Answer and rationale</summary>

**B.** The two solve different problems: a skill packages reusable procedure, a subagent isolates context. A blanket preference (A), duration (C), and existing files (D) do not address that distinction.

</details>

**21. Code Generation with Claude Code: Claude Code Configuration & Workflows.** A team requires that a generated database migration is checked against the live schema before it can be committed. An instruction in project memory asks the model to run that check, and it usually does. The team wants the check to happen whether or not the model decides to run it. What is the correct use of a hook here?

- A. To hold the instructions the model should follow whenever it works on migrations anywhere in this repository.
- B. To store the project context a migration task needs, so that the live schema is available to the model as it works.
- C. To enforce a deterministic action at a defined point, independently of what the model chooses to do on any given run.
- D. To define which model is used for migration work, so that the check is carried out by one capable of doing it well.

<details><summary>Answer and rationale</summary>

**C.** Hooks run as code at fixed points, so they enforce rather than request. Instructions (A) and context (B) belong in project memory, and model choice (D) is configuration.

</details>

**22. Claude Code Configuration & Workflows.** Claude Code performs well for one engineer and inconsistently across the team. What is the most likely cause?

- A. The others need more capable machines
- B. The repository is too large
- C. The others are using different terminals
- D. The working conventions live in one person's local setup rather than in the repository

<details><summary>Answer and rationale</summary>

**D.** Context that is not committed does not travel, which produces exactly this asymmetry. Hardware (A), repository size (B), and terminal choice (C) do not explain a difference in output quality.

</details>

**23. Prompt Engineering & Structured Output.** A pipeline requires output that always validates against a schema. What is the correct approach?

- A. Declare the schema as a tool the model must call, and validate on receipt
- B. Ask for the schema in the prompt and validate afterwards
- C. Ask for JSON and repair malformed output in code
- D. Use a lower temperature

<details><summary>Answer and rationale</summary>

**A.** A declared schema makes the structure part of the contract rather than a request, and validation on receipt closes the loop. Prompt requests (B), downstream repair (C), and temperature (D) all leave the shape to chance.

</details>

**24. Prompt Engineering & Structured Output.** Extraction is accurate for common cases and fails on rare formats. What is the most effective response?

- A. Raise the temperature to encourage flexibility
- B. Add examples covering the rare formats and define what to return when a field is absent
- C. Switch to a larger model
- D. Ask the model to try harder on unusual inputs

<details><summary>Answer and rationale</summary>

**B.** Rare cases fail because they are unspecified, and examples plus an explicit absent-field rule specify them. Temperature (A) adds variance, a larger model (C) is not aimed at the gap, and exhortation (D) is not a specification.

</details>

**25. Structured Data Extraction: Prompt Engineering & Structured Output.** Invoices in your pipeline sometimes carry no purchase-order number, because some suppliers never issue one. The schema has no way to say so, and downstream reconciliation treats those invoices identically to the ones where extraction failed outright. What should the schema define for a field the source document may not contain?

- A. Nothing, since the model will simply omit the field when the document does not contain any value to put in it.
- B. A default value that looks plausible, so that every record comes out complete and can be matched by the steps downstream.
- C. An explicit representation for absence, so that a missing value is distinguishable from one that was never filled in.
- D. A free-text field for notes, so that the extractor can explain in words why the value could not be found in the document.

<details><summary>Answer and rationale</summary>

**C.** Absence must be representable, or downstream code cannot tell a genuine gap from a failure. Silent omission (A) is ambiguous, plausible defaults (B) fabricate data, and a notes field (D) does not make the state machine-readable.

</details>

**26. Structured Data Extraction: Prompt Engineering & Structured Output.** An extraction job has run nightly for three months. Results from March and from June disagree on documents of the same kind, and nobody can establish whether the prompt, the schema, or the model version changed in between, because none of the three was recorded with the output. Which practice most improves consistency across a long-running job?

- A. Randomizing the order in which documents are processed, so that no systematic bias can build up over the course of a run.
- B. Increasing the output token limit, so that a record is never truncated partway through being written out.
- C. Running each document twice and comparing the results, so that a disagreement between the two attempts becomes visible.
- D. Fixing the prompt, the schema, and the model version, and recording them with the output, so that results stay comparable.

<details><summary>Answer and rationale</summary>

**D.** Consistency requires that the things that shape output are pinned and recorded, so results remain comparable and reproducible. Ordering (A) is irrelevant, the token cap (B) affects length, and duplicate runs (C) measure variance without removing it.

</details>

**27. Prompt Engineering & Structured Output.** A prompt mixes the instruction, the data, and the output format in continuous prose. What is the first improvement?

- A. Separate the sections so the instruction, the input, and the required format are distinguishable
- B. Shorten it
- C. Move it into the system prompt
- D. Add emphasis to the format requirement

<details><summary>Answer and rationale</summary>

**A.** Structure lets the model tell instruction from data, which is the most common source of confusion in long prompts. Shortening (B) may remove needed detail, relocation (C) does not clarify, and emphasis (D) does not separate.

</details>

**28. Developer Productivity with Claude: Tool Design & MCP Integration.** An agent that manages build pipelines has fourteen tools, returns JSON from all of them, and reaches three different backing services. Its logs show it regularly calling restart_build when the user asked for the build's logs, and then answering from whatever that returned. What is the strongest indicator that the tool surface needs redesign?

- A. It contains more than ten tools, which is past the number a model can choose between with any reliability.
- B. The model regularly selects a tool that cannot accomplish the request, which means the descriptions do not separate them.
- C. The tools return JSON, so the model has to parse a structure before it can tell whether the call it made succeeded.
- D. The tools are implemented across several services, so their behavior varies in ways the model has no way to see.

<details><summary>Answer and rationale</summary>

**B.** Repeated wrong selection is evidence that the tools are not distinguishable from their descriptions, which is a design fault. Tool count (A), return format (C), and implementation topology (D) are not themselves problems.

</details>

**29. Customer Support Resolution Agent: Tool Design & MCP Integration.** Your support agent is being given a tool that closes a customer's account, which cannot be undone. The team wants assurance that it can only ever be called for the customer in the conversation being handled, and only when the operator is entitled to close accounts at all. How should the tool be designed?

- A. With a description warning the model to be careful, and to call the tool only when closing the account is clearly what was intended.
- B. So that it requires more parameters, which makes closing an account a deliberate act rather than a casual one.
- C. So that authorization and confirmation are enforced outside the model, in the layer that actually executes the call.
- D. So that it is declared last among the tools, leaving the model to reach the safer alternatives before it arrives at this one.

<details><summary>Answer and rationale</summary>

**C.** Irreversibility is controlled by the surrounding system, because a prompt-level warning is a request rather than a guarantee. Extra parameters (B) and ordering (D) do not constrain authority.

</details>

**30. Tool Design & MCP Integration.** A tool returns a large payload that consumes most of the context window. What is the right change?

- A. Increase the context window
- B. Summarize the payload with a second model call
- C. Call the tool less often
- D. Return only what the task needs, with a way to request more detail

<details><summary>Answer and rationale</summary>

**D.** Tools should return task-relevant results rather than everything available, which keeps context for reasoning. A larger window (A) postpones the problem, a second call (B) adds cost and a failure point, and calling less often (C) does not change the payload.

</details>

**31. Code Generation with Claude Code: Tool Design & MCP Integration.** A team is writing the description for a tool that opens a pull request. The drafts on the table variously name the language it is implemented in, the service level it is held to, and the team that owns it. The description's only reader is the model deciding whether to call it. What belongs in it?

- A. What the tool does, when to use it, and what its parameters mean, since those are the things the model's choice actually turns on.
- B. The implementation language and framework, so that the model knows what kind of system it is calling into when it does.
- C. The service level agreement, so that the model can judge whether the call will return inside the time budget it has.
- D. The name of the team that owns it, so that the model can direct a failure to the people who are responsible for fixing it.

<details><summary>Answer and rationale</summary>

**A.** The description is the model's selection guide, so it must answer purpose, applicability, and parameters. Implementation detail (B), service levels (C), and ownership (D) are irrelevant to the choice.

</details>

**32. Context Management & Reliability.** A long agentic run degrades in quality as it proceeds. What is the most likely cause?

- A. The model version changed mid-run
- B. Context has accumulated until relevant material competes with stale material
- C. The temperature was set too low
- D. The tools became slower

<details><summary>Answer and rationale</summary>

**B.** Progressive degradation over a long run is the signature of context accumulation and drift. Versions do not change mid-run (A), low temperature (C) reduces variety rather than quality, and tool latency (D) does not affect correctness.

</details>

**33. Multi-Agent Research System: Context Management & Reliability.** A research run has been going for an hour and is approaching a compaction boundary. Two constraints were set at the start: one jurisdiction is out of scope, and only primary sources may be cited. The team needs both to hold afterwards, and neither is restated anywhere later in the run. What is the right way to carry that state across the boundary?

- A. Rely on the model to remember what mattered, since both constraints were stated clearly at the very beginning of the run.
- B. Increase the context window so that compaction is never reached and the constraints are never put at risk in the first place.
- C. Write the decisions and constraints that must persist into an explicit summary that is carried forward past the boundary.
- D. Restart the task after compaction, so that the run begins again with both of the constraints freshly in context.

<details><summary>Answer and rationale</summary>

**C.** Persistence must be deliberate, because compaction is lossy by design. Relying on recall (A) is unreliable, a larger window (B) only delays the boundary, and restarting (D) discards the work.

</details>

**34. Structured Data Extraction: Context Management & Reliability.** A pipeline extracts dosage figures from clinical documents and writes them into a system clinicians read directly. A wrong figure that happens to look well formed is the outcome the team most needs to prevent, and nothing in the pipeline today distinguishes a confident wrong answer from a correct one. Which measure most improves reliability against silent error?

- A. A larger model, which is wrong less often across the whole range of documents the pipeline is given to read.
- B. A longer prompt that spells out the extraction rules in more detail than the current one manages to do.
- C. More examples in the prompt, so that the model has closer precedents for the documents it is actually being asked about.
- D. A validation step that can reject output and trigger a defined fallback, so that a bad record is caught and handled rather than written.

<details><summary>Answer and rationale</summary>

**D.** Reliability against silent failure requires detection and a defined response, which is what validation with a fallback provides. Model size (A), prompt length (B), and examples (C) improve the average case without catching the bad one.

</details>

**35. Claude Code for Continuous Integration: Context Management & Reliability.** A headless agent has run in CI for a month. The dashboard shows tokens consumed, mean response time, and tool calls per run, all of them stable. The team still cannot say whether the agent is doing its job, because two of last week's runs reported success on work a reviewer then rejected. What should be measured to know whether it is healthy?

- A. Task success against a defined criterion, plus the rate and the shape of the failures that occur when it does not succeed.
- B. Total tokens consumed, which is the clearest available signal of how much work the agent is getting through per run.
- C. Average response time, since a healthy agent completes the runs it is given inside a reasonably predictable window.
- D. The number of tool calls per run, which shows whether the agent is taking an efficient path through the work it is given.

<details><summary>Answer and rationale</summary>

**A.** Health is defined by whether the system accomplishes the task and how it fails when it does not. Tokens (B), latency (C), and call counts (D) are cost and behavior signals that say nothing about correctness.

</details>

**36. Customer Support Resolution Agent: Agentic Architecture & Orchestration.** Your agent loop decides it is finished by checking whether Claude's reply contains a phrase such as "I have resolved this". Tickets occasionally end with a tool call left unexecuted. What is the correct loop control?

- A. Add more completion phrases to the check so fewer are missed
- B. Continue while stop_reason is tool_use and stop when it is end_turn
- C. Cap the loop at five iterations and return whatever is there
- D. Ask Claude at each turn whether it considers the task complete

<details><summary>Answer and rationale</summary>

**B.** The API already states the turn's status, and the loop's job is to read it: tool_use means a tool was requested and must be executed and returned, end_turn means the turn is complete. Reading the prose for completion phrases (A, and the habit the problem describes) infers a mechanical fact from natural language, which is why a requested tool went unexecuted. An iteration cap (C) is a backstop against runaway loops, not a stopping condition. Asking the model (D) adds a turn and still yields prose to parse.

</details>

**37. Multi-Agent Research System: Agentic Architecture & Orchestration.** Your coordinator's prompt tells it to delegate searches to a research subagent, but at run time it never spawns one and answers from its own context instead. The subagent is defined correctly. What should you check first?

- A. Whether the coordinator's model is capable enough to delegate
- B. Whether the subagent's system prompt is too long
- C. Whether the coordinator's allowedTools includes Task
- D. Whether the subagent has been invoked recently enough to be cached

<details><summary>Answer and rationale</summary>

**C.** Spawning a subagent is a tool call, so the coordinator needs that tool available: without Task in allowedTools there is no mechanism to delegate with, and an instruction to delegate cannot create one. The symptom fits exactly, since the model complies as best it can by answering directly. Model capability (A) and prompt length (B) would degrade the delegation rather than remove it, and there is no invocation cache of the kind (D) describes.

</details>

**38. Multi-Agent Research System: Agentic Architecture & Orchestration.** A synthesis subagent is asked to write up findings from a prior analysis subagent. Its output is fluent but omits most of what the analysis found and invents connective detail. The analysis subagent's own output was complete and correct. What explains this?

- A. The synthesis subagent needs a larger context window
- B. The analysis subagent's findings were never passed into the synthesis subagent's prompt, so it had nothing to work from
- C. Synthesis should be done by the coordinator rather than a subagent
- D. The two subagents should share one conversation history

<details><summary>Answer and rationale</summary>

**B.** Subagents run with isolated context and do not inherit the coordinator's history or each other's output, so anything a subagent must reason over has to appear in its own prompt. Given an instruction to synthesize and no findings, a fluent invention is the expected result. A larger window (A) holds nothing extra if nothing was sent. Moving the work (C) does not address what was passed, and shared history (D) is not how subagents are isolated.

</details>

**39. Multi-Agent Research System: Agentic Architecture & Orchestration.** Six independent searches must run before synthesis. Each is self-contained and none depends on another's result. Your coordinator currently issues one Task call per turn and waits. What change makes this concurrent?

- A. Reduce the six searches to three broader ones
- B. Emit all six Task calls in a single coordinator response
- C. Raise the coordinator's token budget so it can hold more at once
- D. Give each search subagent a shorter system prompt

<details><summary>Answer and rationale</summary>

**B.** Parallelism comes from the shape of the response: several Task calls emitted together are dispatched together, whereas one per turn serializes them however independent they are. Merging the searches (A) trades coverage for a speedup that is available without it. A larger budget (C) and shorter prompts (D) change cost and latency per subagent, not whether they overlap.

</details>

**40. Customer Support Resolution Agent: Agentic Architecture & Orchestration.** Your agent must verify a customer's identity with get_customer before it may call process_refund. The system prompt says so clearly, and in the large majority of runs the agent complies. Audit finds a small number of refunds issued without a prior verification. What is the right fix?

- A. State the ordering requirement more emphatically and repeat it
- B. Add an example of the correct order to the prompt
- C. Block process_refund programmatically until get_customer has returned a verified customer ID
- D. Review refunds after the fact and reverse any that were unverified

<details><summary>Answer and rationale</summary>

**C.** A prompt instruction is guidance with a non-zero failure rate, and a financial operation gated on identity is exactly where that rate is unacceptable. A prerequisite enforced outside the model cannot be reasoned past. Emphasis (A) and an example (B) move the rate without bounding it, which is the whole problem. After-the-fact reversal (D) accepts the breach and then tries to undo it, which is not the same as preventing it.

</details>

**41. Multi-Agent Research System: Agentic Architecture & Orchestration.** Asked to survey a broad topic, your coordinator splits it into eight narrow, precisely worded subtopics and delegates one to each subagent. Each subagent returns good material, but reviewers say the survey misses whole areas of the field. What is the flaw?

- A. Eight subagents is too many for a coordinator to aggregate
- B. The subagents should have been given the same subtopic for redundancy
- C. Decomposition that narrow leaves the gaps between subtopics uncovered, and no subagent is responsible for noticing
- D. The subagents need access to each other's results

<details><summary>Answer and rationale</summary>

**C.** Partitioning a broad question into narrow slices makes each slice tractable and makes the spaces between them nobody's job, which is why the parts can all be good while the whole is incomplete. The remedy is a coordinator that evaluates the assembled result for gaps and re-delegates against them. The count (A) is not the issue. Identical subtopics (B) buy duplication instead of coverage, and cross-subagent access (D) addresses attribution rather than scope.

</details>

**42. Customer Support Resolution Agent: Agentic Architecture & Orchestration.** Three backend MCP tools return dates in three different formats. Your agent reasons correctly about each in isolation but compares them wrongly when a ticket involves two systems. You would rather not change the backends. What is the appropriate place to fix it?

- A. Describe each tool's date format in the system prompt and ask the model to convert
- B. Normalize the dates in a hook that intercepts tool results before they reach the model
- C. Add a separate conversion tool the model can call when it needs one
- D. Ask for dates in the output format and let the model infer the rest

<details><summary>Answer and rationale</summary>

**B.** Format reconciliation is deterministic work, and a hook on tool results does it the same way every time before the model ever sees the discrepancy. Describing the formats (A) asks the model to perform a conversion on every comparison, which is the step that is failing. A conversion tool (C) still depends on the model noticing it is needed. Specifying the output format (D) does not touch the inputs being compared.

</details>

**43. Customer Support Resolution Agent: Agentic Architecture & Orchestration.** When your agent escalates a dispute to a human, the handoff is a short free-text summary. Agents receiving them repeatedly re-ask the customer for details the agent already had. What should the handoff carry?

- A. A transcript of the entire conversation, so nothing is lost
- B. A structured payload with the customer's details, the root cause established so far, and the recommended action
- C. A confidence score for the agent's own diagnosis
- D. A link to the agent's trace for the human to read

<details><summary>Answer and rationale</summary>

**B.** The receiving human needs what was established and what is proposed, in named fields they can act on without reconstructing it, which is what stops the re-asking. A full transcript (A) and a trace link (D) both hand over the raw material and leave the reconstruction to be done again. A confidence score (C) describes the diagnosis without conveying it.

</details>

**44. Tool Design & MCP Integration.** A tool that creates an order may be retried by the agent after a timeout, and duplicate orders have appeared. What belongs in the tool's contract?

- A. A longer timeout
- B. An idempotency key supplied by the caller, so a retry with the same key returns the original result instead of creating a second order
- C. A check that no similar order exists
- D. Instructions telling the agent not to retry

<details><summary>Answer and rationale</summary>

**B.** Retries are a property of agents and of networks, so a tool with side effects has to be safe to call twice. A key the caller provides lets the service recognize the repeat and return the first outcome. A longer timeout (A) reduces how often the retry happens. A similarity check (C) guesses at intent and will refuse legitimate duplicate orders. Forbidding retries (D) asks the agent to behave perfectly in exactly the conditions where it cannot tell what happened.

</details>

**45. Claude Code Configuration & Workflows.** A repeated multi-step review procedure should be available to the whole team as a single invocation. What is the right mechanism?

- A. A shared document describing the steps
- B. A longer CLAUDE.md
- C. A saved chat transcript
- D. A custom slash command or skill committed to the repository

<details><summary>Answer and rationale</summary>

**D.** Repeatable team procedures belong in committed commands or skills, not prose.

</details>
**46. Context Management & Reliability.** Subagents return full source documents to the coordinator, which then exceeds its context limit. What is the correct design change?

- A. Have subagents return structured findings with citations while raw sources stay at the edge or in a scratchpad
- B. Give the coordinator a larger model
- C. Reduce the number of subagents to one
- D. Truncate each document to its first page

<details><summary>Answer and rationale</summary>

**A.** Delegation exists to keep bulk at the edge and move distilled results.

</details>
**47. Context Management & Reliability.** Final reports attribute claims to the wrong sources even though each subagent is individually accurate. What is the likely cause?

- A. The synthesis model is too small
- B. The handoff format does not carry claim and source together, so provenance is lost between stages
- C. The search subagent returns too many results
- D. Reports are generated before analysis completes

<details><summary>Answer and rationale</summary>

**B.** Provenance survives handoffs only when the format carries claim and source together.

</details>
**48. Context Management & Reliability.** A subagent fails permanently on one source. What should the coordinator receive?

- A. Nothing, so the report proceeds
- B. A silent retry loop until it succeeds
- C. A propagated error with enough context to decide between retry, exclusion with a noted gap, or abort
- D. A generic failure flag with no detail

<details><summary>Answer and rationale</summary>

**C.** Errors must propagate with enough context for the coordinator to choose a recovery path.

</details>
**49. Context Management & Reliability.** Your team reports 97% accuracy measured only on records that passed validation. Why is that number misleading?

- A. Accuracy should be measured per field, not per record
- B. 97% is too low to report
- C. Validation and accuracy are unrelated
- D. It excludes the failures, so it measures where the system already succeeded rather than the true rate across all documents

<details><summary>Answer and rationale</summary>

**D.** Measuring only validated records is a biased sample; calibration needs coverage of all documents.

</details>

**50. Context Management & Reliability.** A reliability requirement says wrong output must never reach the user unnoticed. What does the design need?

- A. A more capable model
- B. More examples in the prompt
- C. A detection step with a defined action when it fires
- D. A longer context window

<details><summary>Answer and rationale</summary>

**C.** Preventing silent error requires detection plus a response. Capability (A), examples (B), and context (D) improve the average case without catching the bad one.

</details>

---

These questions are the maintainer's original work for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock exam](mock-exam-1.md) · [Repository index](../README.md)
