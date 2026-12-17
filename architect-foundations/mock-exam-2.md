# Mock exam 2: Architect – Foundations

A second timed practice exam in the official style, with fifteen questions that appear nowhere else in this repository. Take it after [mock exam 1](mock-exam-1.md) and the [practice questions](practice-questions.md), when you want a fresh measure rather than a review. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 30 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 60 items in 120 minutes, which is 120 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. The real exam presents 4 scenarios drawn from the published 6; this mock samples across all of them. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A pipeline has four steps whose order never varies and whose outputs are each checkable. What should it be?

- A. An agent that plans each run
- B. Four agents, one per step
- C. A deterministic workflow with model calls at defined points
- D. A single prompt covering all four steps

**2.** An architect splits a long-running research agent into a coordinator and three subagents, one per source type. Output quality falls: the subagents re-ask questions the coordinator had already resolved, and two of them contradict a scope constraint the user set in the opening turn. The coordinator's own prompt still contains that constraint. What is the principal cost of the decomposition that this failure illustrates?

- A. A subagent starts from the context its handoff carries and nothing more, so anything the coordinator established must be restated in the delegation itself.
- B. A subagent must be given a larger model than the coordinator, because it receives less context and has to infer more from what it is sent.
- C. A subagent cannot call tools of its own, so every tool result has to be fetched by the coordinator and passed down in the handoff.
- D. A subagent doubles the token cost of the work in every case, because the coordinator's context is re-sent in full with each delegation.

**3.** An autonomous step would modify production data. What does the architecture require?

- A. A more capable model
- B. A longer system prompt describing caution
- C. A retry policy
- D. A checkpoint where a person authorizes the action, or a reversible mechanism

**4.** An agent in production produced a wrong refund once overnight and has not reproduced the fault since. The on-call engineer has the final response the agent returned, the total tokens it consumed, and the model version it ran on. The run crossed four tool calls. Which additional artifact most directly supports diagnosing what went wrong?

- A. The final output the agent returned, read closely for internal inconsistencies that would indicate where its reasoning first went astray.
- B. A per-step trace recording each step's inputs, the tool calls it made and the outputs it received, so the run can be reconstructed step by step.
- C. The total token count for the run, compared against the agent's historical average to establish whether it took an unusually long path.
- D. The model version the run executed on, checked against the release notes for behavior changes that could explain the wrong decision.

**5.** A team of eight engineers adopts Claude Code. Within a month their reviews fill with disagreements about conventions the team had already settled: test placement, error-wrapping style, and whether generated code may add dependencies. Each engineer had told Claude the conventions themselves, slightly differently. Where should those repository-wide conventions live?

- A. In each developer's own local configuration, so an engineer can tune the conventions to the part of the codebase they work in most.
- B. In a CLAUDE.md committed to the repository, so the conventions are shared, versioned, and reviewed alongside the code they govern.
- C. In the team's chat channel as a pinned message, so the conventions are easy to find and can be updated without opening a pull request.
- D. In the CI configuration only, so the conventions are enforced at the point where a violation would actually block a merge.

**6.** A platform team wants to run Claude Code headlessly in CI and has four candidate tasks to start with. They want the first one to succeed unattended, with no engineer watching the run and no opportunity to steer it mid-execution. Which of the four is best suited to headless execution?

- A. Exploratory debugging of an unfamiliar intermittent failure, where the next thing worth examining depends on what the previous step turned up.
- B. Designing the architecture of a new module, where the trade-offs have to be weighed against constraints the team has not yet written down.
- C. Pair programming alongside a developer, who redirects the work as soon as an approach turns out to be heading somewhere unproductive.
- D. A repeatable, well-specified check that runs on every pull request, where the task is bounded in advance and the result needs no interpretation.

**7.** A team requires that every file Claude Code writes is formatted before it is committed. An instruction in CLAUDE.md telling the model to run the formatter works most of the time, but unformatted files still reach review perhaps once a week, and the team treats the guarantee as absolute. Which mechanism enforces it, and what is that mechanism for?

- A. A hook, which runs a deterministic action at a defined point in the lifecycle, independently of whether the model chose to take that action.
- B. A skill, which stores reusable instructions the model can load when it recognizes that the current task calls for them.
- C. Project memory, which holds the context and conventions the model should apply across every session in the repository.
- D. A model setting, which selects a more capable model so that the instruction is followed reliably rather than most of the time.

**8.** A pipeline needs output that always conforms to a fixed shape. What is the correct mechanism?

- A. Requesting the shape in the prompt and parsing the result
- B. Post-processing prose with regular expressions
- C. Declaring the shape as a schema the model must satisfy, and validating on receipt
- D. Lowering the temperature

**9.** An extraction pipeline reads purchase-order numbers from supplier invoices into a fixed schema. Some suppliers genuinely issue invoices with no purchase-order number at all. Downstream reconciliation currently cannot distinguish those invoices from ones where extraction failed, and both are being routed to the same manual queue. How should the schema handle a value the source may not contain?

- A. Omit the field from the output when no value is found, so the consumer can test for its presence and treat a missing key as the absent case.
- B. Supply a plausible default such as the invoice number, so that every record is complete and reconciliation has something to match against.
- C. Return an empty string in all cases where no value was read, so the field's type never varies and consumers need no special handling.
- D. Define an explicit representation for absence, so that a genuine gap in the source is distinguishable from a failure to extract the value.

**10.** Extraction succeeds on typical inputs and fails on unusual ones. What is the most effective response?

- A. Raise the temperature
- B. Use a larger model
- C. Add examples covering the unusual formats and state what to return when a field is missing
- D. Ask the model to be careful with unusual inputs

**11.** An agent exposes two retrieval tools whose descriptions read 'Retrieves account information' and 'Retrieves account history'. Logs show the model calls the first when the user asks about past transactions, gets a response that cannot answer the question, and then answers from it anyway. Three rounds of prompt revision have not changed the rate. What is the clearest sign that the tool surface itself needs redesign?

- A. The surface exposes more than five tools, which is past the point where a model can hold the whole set in view when it chooses.
- B. The model repeatedly selects a tool that cannot satisfy the request, which means the descriptions do not distinguish the tools from one another.
- C. The tools are implemented in different backing services, so their responses arrive in shapes the model has to reconcile before using them.
- D. The tools return large payloads, so the useful field is buried among others the model has to read past to find it.

**12.** An operations agent is given a tool that permanently deletes customer records. The team wants a guarantee that it can only ever delete records belonging to the tenant whose request is being handled, and only when the operator holds the delete permission. How should that constraint be imposed?

- A. By enforcing authorization and tenant scope outside the model, in the layer that executes the call, so the limit holds whatever the model requests.
- B. By writing a description that warns the model to use the tool carefully and only when deletion is clearly what the operator intended.
- C. By requiring more parameters on the call, so that deleting a record takes deliberate effort and cannot happen through a casual invocation.
- D. By declaring it last among the tools, so the model reaches the safer alternatives first and only arrives at deletion when nothing else fits.

**13.** An MCP integration exposes an entire database through one general query tool. What is the architectural concern?

- A. The model's authority is unbounded, and least privilege cannot be applied
- B. It will be slow
- C. It uses too many tokens
- D. It cannot return structured output

**14.** An agent must answer a question about a repository of nine thousand files. Reading the tree into context is not possible. What does the design do instead?

- A. Raise the context limit and read as much of the tree as fits
- B. Search and read selectively, pulling in only the files a step actually needs and discarding them once their finding is recorded
- C. Summarize every file once and keep all the summaries in context
- D. Split the repository across nine agents

**15.** A long-running agent session crosses a compaction boundary. Before it, the user had ruled out one vendor on legal grounds and capped the budget. After it, the agent recommends the excluded vendor and exceeds the cap, having retained the general shape of the task but not those two constraints. What must happen for state like this to survive compaction?

- A. Nothing further is required, because the model retains the constraints that matter to the task and discards only incidental detail.
- B. The context window must be enlarged, so that the session reaches its end without ever hitting a compaction boundary.
- C. The decisions and constraints that must persist are written into an explicit carried-forward summary, because compaction is lossy by design.
- D. The run must restart from the beginning, since a session that has been compacted can no longer be trusted to honor its earlier turns.

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Agentic Architecture & Orchestration | A known fixed order is encoded rather than rediscovered, which is cheaper and testable per step. Runtime planning (A, B) adds nondeterminism, and one prompt (D) removes the checkpoints |
| 2 | A | Agentic Architecture & Orchestration | Delegation buys isolation and pays in context, which is why handoffs must be explicit. A subagent does not require a larger model (B), can use tools (C), and cost varies with the work (D) |
| 3 | D | Agentic Architecture & Orchestration | Irreversible external effects need an authorization boundary or reversibility, enforced outside the model. Capability (A), instruction (B), and retries (C) do not bound the consequence |
| 4 | B | Agentic Architecture & Orchestration | A per-step trace reconstructs a nondeterministic run, which is what diagnosis needs. The final output (A), token totals (C), and version (D) do not show where it diverged |
| 5 | B | Claude Code Configuration & Workflows | Committed project memory is shared, versioned, and reviewed with the code. Local configuration (A) does not propagate, chat (C) is not read as context, and CI (D) covers automation rather than interactive work |
| 6 | D | Claude Code Configuration & Workflows | Headless execution suits bounded, repeatable work that runs unattended. Exploration (A), design (B), and pairing (C) all depend on a person in the loop |
| 7 | A | Claude Code Configuration & Workflows | Hooks execute as code at fixed points, which is how a guarantee is enforced. Instructions (B) and context (C) belong in project memory, and model choice (D) is configuration |
| 8 | C | Prompt Engineering & Structured Output | A declared schema makes the shape a contract rather than a request, and validation closes the loop. Prompt requests (A), text parsing (B), and temperature (D) leave the shape to chance |
| 9 | D | Prompt Engineering & Structured Output | Absence must be representable so a genuine gap is distinguishable from a failure. Silent omission (A) is ambiguous, a plausible default (B) fabricates, and an empty string (C) conflates absence with an empty value |
| 10 | C | Prompt Engineering & Structured Output | The unusual cases fail because they were never specified, and examples plus a missing-value rule specify them. Temperature (A) adds variance, model size (B) is not aimed at the gap, and exhortation (D) is not specification |
| 11 | B | Tool Design & MCP Integration | Repeated wrong selection indicates the tools are not distinguishable from their descriptions, which is a design fault. Tool count (A) and implementation topology (C) are not faults, and payload size (D) is a separate problem |
| 12 | A | Tool Design & MCP Integration | Destructive capability is bounded by the surrounding system, since a description is a request rather than a control. Extra parameters (C) and ordering (D) do not limit authority |
| 13 | A | Tool Design & MCP Integration | A single unrestricted tool removes the ability to scope what the model may reach. Speed (B) and tokens (C) are secondary, and structured output (D) is achievable either way |
| 14 | B | Context Management & Reliability | Exploration at this size is a retrieval problem: the agent reads what the current step needs and keeps the finding rather than the file |
| 15 | C | Context Management & Reliability | Compaction is lossy, so persistence must be deliberate. Relying on recall (A) is unreliable, a larger window (B) only moves the boundary, and restarting (D) discards the work |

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
