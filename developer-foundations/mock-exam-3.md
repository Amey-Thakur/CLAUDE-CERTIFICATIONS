# Mock exam 3: Developer – Foundations

The third and final timed practice exam, with fifteen more questions that appear nowhere else in this repository. Save it for the week you intend to book: taken cold, after the [first](mock-exam-1.md) and [second](mock-exam-2.md) mocks, it is the closest thing here to a readiness check. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

> [!TIP]
> Stuck on a question afterwards? The [prompts for studying with Claude](../guide/prompts.md) include one for working through a question you got wrong, and one for drilling a whole domain.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix follows the published blueprint to within one item in each domain. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** A request fails with an authentication error after working for months. What is the most likely cause?

- A. A transient service fault
- B. The prompt became too long
- C. A credential that expired, was rotated, or lost its permissions
- D. The model was deprecated

**2.** An integration handles thousands of concurrent requests and logs each response as it arrives. When a customer reports a wrong answer, nobody can establish which request produced it, because the logs record responses without anything tying them back. The team adds a correlating identifier. What is its purpose?

- A. It lets a specific response be traced back to the request that produced it.
- B. It reduces token cost, since the identifier stands in for context that would otherwise have to be resent.
- C. It improves model accuracy, since the model can use the identifier to keep concurrent requests distinct.
- D. It is required by the API, which rejects any request that arrives without one attached to it.

**3.** An integration must handle a response that stops early because the model called a tool. What does the application do next?

- A. Treat it as an error and retry
- B. Return the partial text to the user
- C. Increase the output token limit
- D. Execute the tool and return its result so the model can continue

**4.** A feature's traffic arrives in bursts: quiet for an hour, then several hundred requests in a minute when a scheduled report fires. During the bursts the integration hits rate limits and drops work outright. An engineer proposes putting a queue in front of the model. What is the strongest reason to do so?

- A. It makes responses more accurate, since each request is then handled at a moment when the service has capacity.
- B. It absorbs bursts so that load stays within the rate limits without any work being dropped.
- C. It reduces the token count, since requests can be combined with one another while they wait to be sent.
- D. It removes the need for retries, since anything placed on the queue is guaranteed to be delivered eventually.

**5.** A release pipeline must run Claude Code non-interactively and fail the build on a policy violation it reports. Which operating mode and output arrangement fits?

- A. Interactive mode, with a reviewer reading the transcript
- B. Headless invocation whose structured output the pipeline parses, with the exit status deciding the build
- C. Plan mode, so the pipeline can approve the plan
- D. A saved session the pipeline resumes each run

**6.** A team selects a model whose context window is many times larger than its longest prompt, on the reasoning that headroom cannot hurt. The task itself is a short classification over a few hundred tokens, run at high volume. What is the practical consequence of that choice?

- A. Better accuracy on every task, since the model with the larger window is more capable across the board.
- B. Fewer rate limit errors, since a larger window admits more work within each request that is made.
- C. More reliable structured output, since the model has room to lay its answer out carefully before returning it.
- D. Cost and latency that the task does not require.

**7.** A team is under pressure to cut spend on a summarization feature. Volume has tripled this quarter, users have begun complaining about latency, and the budget for the feature is already exceeded. Someone proposes switching to a smaller model straight away. How should the team decide when to move the task?

- A. When measurement shows the smaller model meets the task's stated quality bar.
- B. When the budget is exceeded, since cost is the constraint that is actually forcing the change to be considered.
- C. When the task becomes high volume, since volume is what makes a per-call saving add up to anything material.
- D. When latency becomes a common complaint, since the people using it are the ones who decide whether it is fast enough.

**8.** A long-running agent needs to keep a decision it made twenty steps ago. What is the correct mechanism?

- A. Rely on the context window retaining it
- B. Increase the temperature
- C. Write it into an explicit state that is carried forward regardless of compaction
- D. Restart the agent periodically

**9.** Two designs are proposed for the same document pipeline. In the first, four steps always run in the same order and each step's output is checked before the next begins. In the second, the model decides at each point which of eight tools to call next. What distinguishes a workflow from an agent in practice?

- A. Workflows are shorter, completing in fewer steps than an agent would take over the same piece of work.
- B. Agents cannot use tools, and must rely on whatever the model can do within a single call to it.
- C. Workflows cannot call the model, and are limited to deterministic code running between their steps.
- D. In a workflow the control flow is fixed in advance; in an agent the model chooses the next step.

**10.** A prompt contains an instruction that contradicts an example in the same prompt. What is the likely outcome?

- A. The instruction always wins
- B. The example always wins
- C. Behavior becomes unpredictable between the two
- D. The request is rejected

**11.** A prompt runs to thirty thousand tokens: a long corpus, then the key constraint, then more corpus, then the question. The same constraint is obeyed reliably in the team's short test prompts and missed in the long ones. What is the effect of placing the most important instruction in the middle of a prompt this long?

- A. None, since position within a prompt has no bearing on how closely an instruction ends up being followed.
- B. It is more likely to be overlooked than it would be at either boundary of the prompt.
- C. It is followed more closely, since the material around it gives the instruction context to be applied against.
- D. It causes an error, since an instruction is expected either before or after the material that it governs.

**12.** A tool returns a customer record of several thousand tokens. In the traces, the model uses only the record's id, which it passes straight into a second tool call; the rest of the record is never referred to again. When should a tool return an identifier rather than the full object?

- A. When the object is large and the model only needs it in order to make a subsequent call.
- B. Never, since the model needs the full object in order to reason about what it is working with.
- C. Always, since returning less is the cheapest available option in every situation the tool might meet.
- D. Only for write operations, where the object is being changed rather than simply read back.

**13.** An MCP server is added and the agent's success rate falls. What should be checked first?

- A. Whether the new tools overlap with existing ones and have distinguishable descriptions
- B. The server's uptime
- C. The model version
- D. The network latency

**14.** A model output will be rendered directly into a web page. What must the application do?

- A. Nothing, model output is safe
- B. Treat the output as untrusted and escape or sanitize it before rendering
- C. Ask the model not to produce markup
- D. Use a larger model

**15.** A prompt change fixes the handling of multi-product tickets, and the team confirms the fix on twenty examples of exactly that case. Two weeks later it emerges that single-product tickets, which had always worked, have been misrouted ever since the change went in. What does a regression suite protect against that a one-off evaluation does not?

- A. Slow responses, by establishing a latency baseline that the system is held to from then onwards.
- B. Rate limits, by bounding how many calls the evaluation itself is permitted to make in a run.
- C. A change that improves the target behavior while quietly breaking another.
- D. Cost increases, by measuring tokens per call across the whole suite every time that it is run.

---

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | C | Applications and Integration | Authentication failures point at the credential rather than the payload. A transient fault (A) presents differently, and neither prompt length (B) nor deprecation (D) produces an auth error |
| 2 | A | Applications and Integration | Correlation exists for traceability, which is what debugging asynchronous or batched work depends on. It does not affect cost (B) or accuracy (C), and it is a design practice rather than a requirement (D) |
| 3 | D | Applications and Integration | A tool-use stop is a handoff, and the loop continues once the result is returned. Retrying (A) repeats the request, returning partial text (B) discards the work, and the token limit (C) is unrelated |
| 4 | B | Applications and Integration | A queue smooths demand against a rate-limited dependency. It does not change accuracy (A) or token counts (C), and retries remain necessary (D) |
| 5 | B | Claude Code | Automation needs a non-interactive invocation and machine-readable output; a transcript a person reads is not a build gate |
| 6 | D | Model Selection and Optimization | Unused capacity is paid for in cost and time. A larger window does not itself improve accuracy (A), reduce rate limiting (B), or make structure more reliable (C) |
| 7 | A | Model Selection and Optimization | The decision is evidence-led against a defined bar. Budget (B), volume (C), and latency (D) create pressure to look, but they do not establish that quality holds |
| 8 | C | Agents and Workflows | Durable state must be explicit, because context is finite and compaction is lossy. Relying on the window (A) fails at length, temperature (B) is unrelated, and restarting (D) loses the decision |
| 9 | D | Agents and Workflows | Who decides the next step is the distinction that matters. Length (A) is incidental, agents do use tools (B), and workflows do call the model (C) |
| 10 | C | Prompt and Context Engineering | Contradictory signals produce inconsistent behavior rather than a defined precedence. Neither the instruction (A) nor the example (B) reliably wins, and the request is not rejected (D) |
| 11 | B | Prompt and Context Engineering | Material at the edges of a long input is attended to more reliably than material buried in the middle. Position is not neutral (A) or advantageous here (C), and it does not error (D) |
| 12 | A | Tools and MCP | Returning a handle keeps context free when the payload is only needed for a later call. Always returning everything (B) or nothing (C) ignores the task, and the rule is not about writes (D) |
| 13 | A | Tools and MCP | A new tool surface most often degrades selection through overlap and unclear descriptions. Uptime (B) and latency (D) present as errors or slowness, and the model did not change (C) |
| 14 | B | Security and Safety | Anything rendered into a page is escaped regardless of source, since output can be influenced by input. Assuming safety (A) and instructing the model (C) are not controls, and model size (D) is irrelevant |
| 15 | C | Eval, Testing, and Debugging | Regressions are silent by definition and are caught by continuously testing what must not break. Latency (A), limits (B), and cost (D) are operational signals rather than correctness |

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
