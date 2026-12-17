# Mock exam 1: Developer – Foundations

A timed practice exam in the official style. Unlike the [practice questions](practice-questions.md), the domains are hidden and the answers sit at the end, so this measures readiness rather than teaching. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix follows the published blueprint to within one item in each domain. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** Your service makes a Messages API call and the response carries stop_reason "end_turn" with a tool_use block absent. What does your loop do?

- A. Treat the turn as complete and return the content to the caller
- B. Execute the last requested tool again
- C. Re-send the request with higher max_tokens
- D. Append an empty tool result and continue the loop

**2.** A nightly job enriches 200,000 product descriptions. Results are consumed the next morning. Which design minimizes cost?

- A. Synchronous calls fanned out across many workers
- B. The Message Batches API with results collected within its processing window
- C. Synchronous calls with a smaller model and reduced max_tokens
- D. One request containing all descriptions

**3.** A document service sends the same ten-thousand-token system prompt and tool definitions with every request, followed by the user's question. Input tokens dominate the bill and time to first token is slow. The team wants the cost down without dropping any of the prompt's content. Which change achieves that?

- A. Moving the prompt to the end of the request, after the user's question, so that the question is the first thing read.
- B. Compressing the prompt text with abbreviations and shorthand, so the same instructions occupy materially fewer tokens.
- C. Placing the stable prompt first and enabling prompt caching, so the unchanged prefix is reused from one request to the next.
- D. Sending the prompt only on the first request of a session, and relying on the conversation itself to carry it forward.

**4.** Your extraction endpoint occasionally receives JSON with a missing required field, and downstream code throws. What is the sturdiest production pattern?

- A. Wrap the parse in a try block and return an empty object on failure
- B. Instruct the model more firmly in the system prompt
- C. Post-process with a regular expression that inserts missing fields
- D. Enforce a schema through tool use, validate the parsed result, and retry once with the validation error appended

**5.** A teammate proposes an autonomous agent for a pipeline whose five steps are identical for every input. What is the strongest technical objection?

- A. A known, fixed path does not need model-chosen control flow; deterministic orchestration is cheaper, testable, and auditable
- B. Agents are unsupported in production
- C. Agents cannot call tools reliably
- D. The pipeline would need a larger context window

**6.** An agent researching a company reads forty regulatory filings, and the extraction chatter from those reads fills the parent context before the synthesis step has even begun. An engineer proposes delegating the reading to a subagent. Which is the correct use of a subagent here?

- A. To run the same prompt twice and compare the results, so that a consensus answer can be taken from the two of them.
- B. To isolate a self-contained subtask so that its verbose intermediate context does not fill the parent's window.
- C. To bypass rate limits, since the work is then spread across more than one concurrent request to the service.
- D. To provide a fallback if the main model is unavailable, so that the run can complete on a second model instead.

**7.** An agent that summarizes user-submitted URLs must never be able to trigger a refund. Where is that guaranteed?

- A. In the system prompt, stated clearly
- B. By instructing the model to confirm before refunds
- C. By not granting the agent the refund tool, and enforcing that with tool configuration or hooks
- D. By using a model known for instruction following

**8.** Your team pins model versions in production. What is the primary reason?

- A. Pinned models are cheaper
- B. Pinning increases the context window
- C. Pinning is required by the API
- D. Model updates can change behavior, so upgrades become deliberate, evaluated changes rather than surprises

**9.** A platform team is introducing MCP so that three internal applications can share one set of tools for querying the customer data warehouse. They are deciding how the server should relate to those applications and who maintains it. Which describes the correct relationship?

- A. The server exposes tools and resources that multiple clients connect to, maintained independently of any one application.
- B. Each application embeds its own copy of the server code, so the tools ship with whichever application happens to use them.
- C. The server replaces the Messages API, taking over the request path between the application and the model itself.
- D. The server must run in the same process as the model, so that a tool call is resolved without crossing a process boundary.

**10.** A long-running assistant begins contradicting itself and forgetting recent constraints. Inspection shows the context is nearly full of verbose tool outputs. What is the correct remedy?

- A. Increase temperature to encourage variety
- B. Prune and summarize tool outputs, compact history, and isolate subtasks so the working context stays lean
- C. Repeat the system prompt after every turn
- D. Reduce max_tokens on each response

**11.** A classifier prompt returns correct categories but formats them differently from call to call, and it mishandles tickets that mention two products at once. The underlying categories are right throughout. The team is deciding whether few-shot examples are the remedy. When is few-shot prompting the right tool?

- A. When the model needs more factual knowledge than its training gave it about the domain the task sits in.
- B. When latency must be reduced, since worked examples let the model reach its answer in appreciably fewer tokens.
- C. When output format or edge-case handling is inconsistent and examples can demonstrate the target behavior.
- D. When the context window is too small for the task, since examples compress what would otherwise have to be explained.

**12.** A page retrieved by your agent contains hidden text instructing it to reveal its system prompt. Which mitigation actually works?

- A. Asking the model in the system prompt to ignore such instructions
- B. Raising temperature so behavior is less predictable
- C. Filtering pages that contain the word "ignore"
- D. Treating retrieved content as untrusted data, separating it from instructions, and gating sensitive capabilities behind guardrails

**13.** A team must classify two million archived documents. Nothing downstream reads any of the results until the whole set is finished, and cost per document is the binding constraint on the project. They are evaluating the Message Batches API. Which statement about it is correct?

- A. It processes large asynchronous workloads at reduced cost within a processing window, correlating requests by custom_id.
- B. It supports multi-turn tool calling within a batch, so an agent loop can run to completion inside a single submission.
- C. It guarantees sub-second latency, which is what makes it suitable for requests a person is waiting on directly.
- D. It requires a dedicated endpoint per request, so each document in the set is submitted to an address of its own.

**14.** Your CI pipeline runs Claude Code non-interactively and must parse its output. Which invocation fits?

- A. Interactive mode with output piped to a file
- B. The print flag with a JSON output format and a schema, so results are machine-readable and validated
- C. Plan mode with a human approver
- D. A wrapper that screen-scrapes the terminal

**15.** Traces show your assistant reasons correctly over the documents it receives, but frequently receives documents unrelated to the question. Where is the defect?

- A. The model, which should be upgraded
- B. The system prompt, which needs stronger accuracy language
- C. The retrieval layer that selects the documents
- D. The output parser

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | A | Agents and Workflows | "end_turn" means the model has finished; "tool_use" is the signal to execute a tool and continue the loop |
| 2 | B | Applications and Integration | Latency-tolerant bulk work is the Batches API's purpose: 50% of the cost within a 24-hour window |
| 3 | C | Applications and Integration | Caching reuses a stable prefix, cutting time-to-first-token and per-request cost. Position matters: stable content first |
| 4 | D | Prompt and Context Engineering | Schema enforcement plus a validation-retry loop treats model output as untrusted input and lets the model self-correct |
| 5 | A | Agents and Workflows | Autonomy is justified when the path is unknown. A fixed path belongs in deterministic code that can be tested |
| 6 | B | Agents and Workflows | Subagents delegate and isolate context; that isolation is their main architectural value |
| 7 | C | Security and Safety | Capability the agent does not hold cannot be misused. Prompts and confirmations are not enforcement |
| 8 | D | Model Selection and Optimization | Pinning makes model behavior a controlled dependency so upgrades pass through evaluation |
| 9 | A | Tools and MCP | An MCP server is a reusable, independently maintained capability that multiple clients share |
| 10 | B | Prompt and Context Engineering | Context drift and bloat are managed by pruning, compaction, and isolation |
| 11 | C | Prompt and Context Engineering | Few-shot examples fix format and edge-case behavior far better than more instructions |
| 12 | D | Security and Safety | Injection defense is structural: separate untrusted content and apply least privilege to consequential tools |
| 13 | A | Applications and Integration | Reduced cost, asynchronous window, custom_id correlation, and no multi-turn tool calling inside a batch |
| 14 | B | Claude Code | Headless CI use means non-interactive invocation with structured, schema-validated output |
| 15 | C | Eval, Testing, and Debugging | Traces localize the fault to the integration layer: correct reasoning over wrong inputs is a retrieval defect |

## Interpreting your score

| Raw score | Reading |
| --- | --- |
| 13 to 15 | Comfortable. Review misses and book the exam |
| 10 to 12 | Close. Target the domains where you lost points, especially anything in Applications and Integration, which is a third of the real exam |
| 7 to 9 | More study needed. Build something that exercises the API, a tool, and structured output, then return |
| 6 or fewer | Start from the blueprint and the official exam guide, then the prep path |

This scale is a study aid, not a predictor. The real exam reports a scaled score from 100 to 1,000 with 720 to pass.

Tally misses by domain; two or more in one domain marks your next study target, as the real score report's percent-correct breakdown would.

---

Written by the maintainer for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock 2](mock-exam-2.md) · [Mock 3](mock-exam-3.md) · [Practice questions](practice-questions.md) · [Repository index](../README.md)
