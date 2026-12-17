# Mock exam 2: Developer – Professional

A second timed practice exam in the official style, with no questions shared with [mock exam 1](mock-exam-1.md). Domains are hidden and the answers sit at the end. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix is the published blueprint's, domain for domain, so the time you spend here is spread as the real paper spreads it. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

<!-- mock-conditions:end -->

---

## Questions

**1.** Your Claude service is multi-tenant. One customer's batch job starves everyone else during business hours. What is the correct control?

- A. Ask the customer to run the job overnight
- B. Per-tenant quotas with queueing, so one tenant cannot consume the shared rate limit
- C. A larger rate limit from the provider
- D. A faster model for the batch job

**2.** You are rolling out a new system prompt to a live agent. What makes the rollout reversible in practice rather than in principle?

- A. Keeping the old prompt in a comment
- B. Versioned prompts, progressive rollout to a traffic slice, and a measured gate that triggers rollback
- C. Deploying at a quiet hour
- D. Telling support the prompt changed

**3.** Traces show that one tool accounts for 70% of total agent latency, although it is called rarely. What should you examine?

- A. The model's thinking time
- B. That tool's own latency distribution and whether its calls can run in parallel with others
- C. The total number of tools
- D. The size of the system prompt

**4.** An agent that passed every offline evaluation performs poorly on live traffic. What is the most likely gap?

- A. The model changed between evaluation and deployment
- B. The offline set does not represent live input distribution, so online measurement is needed
- C. The agent needs a larger context window
- D. Production uses a different API key

**5.** A regression suite takes 50 minutes and engineers have started skipping it. What is the right response?

- A. Remove the suite
- B. Tier it: a fast subset gates every change, the full suite runs before release
- C. Require everyone to wait
- D. Run it only weekly

**6.** Your agent calls an internal API that occasionally returns a 500. Currently the agent surfaces the raw error to the user. What should it do instead?

- A. Retry forever until it succeeds
- B. Return a structured error the agent can reason about, with a retryable flag, and degrade gracefully if it persists
- C. Hide the error and return an empty answer
- D. Switch to a different model

**7.** You need to prove that an agent did what it claimed during a security review. What makes that possible?

- A. The chat transcript
- B. Audit logging of security-relevant actions, tied to an agent identity, with least-privilege permissions
- C. A screenshot of the final output
- D. The model version number

**8.** An agent fleet works on a monorepo. Agents increasingly produce changes that conflict with each other's in-flight work. What is the fix at fleet level?

- A. Reduce the fleet to one agent
- B. Decompose by ownership and give each agent an isolated worktree, then sequence merges
- C. Increase each agent's timeout
- D. Have agents rebase continuously during work

**9.** Retrieval returns the right documents, but the answer omits a qualifying clause that appears in the source. Where do you look?

- A. The embedding model
- B. Chunking, which may have separated the clause from the claim, and the grounding instructions
- C. The rate limit
- D. The reranker's score threshold only

**10.** An operator needs to change an agent's standing instructions part-way through a long conversation without discarding the prompt cache that makes each turn affordable. Where should the change go?

- A. Rewritten into the system prompt, since that is where standing instructions belong
- B. Appended after the cached prefix, so the cached portion is untouched and only what follows it is new
- C. Applied by restarting the conversation with the new instructions
- D. Inserted before the earliest cached content so it takes precedence

**11.** A long-running agent must survive a deployment that restarts its process mid-task. What property makes that safe?

- A. A retry wrapper around the whole task
- B. Checkpointed state with resumability, so the task restarts from its last durable point
- C. A longer request timeout
- D. Running the agent on a dedicated host

**12.** A supervisor dispatches an unbounded number of workers depending on what it finds, and a single request occasionally costs a hundred times the median. What is the right control?

- A. A smaller model for the workers
- B. A budget for the whole request, in workers and in tokens, that the supervisor spends against and that stops dispatch when exhausted
- C. A per-worker timeout
- D. An alert when a request becomes expensive

**13.** Your agent can browse the web and read a private customer database. Security asks what single change most reduces exfiltration risk.

- A. Disabling the browser tool during business hours
- B. Removing the agent's outbound communication path, or separating browsing and database access into agents that cannot both act
- C. Instructing the agent not to combine the two
- D. Logging all database reads

**14.** Latency is fine at the median and terrible at p99, and the slow requests all involve the same tool chain. What does this suggest?

- A. The model is inconsistent
- B. A tail-latency problem concentrated in a cohort, which sampling by cohort will expose and parallelization or caching may fix
- C. Network congestion affecting all traffic
- D. The context window is too small

**15.** Prompt caching is configured and the prompt is unchanged, yet per-request cost matches the uncached figure. Which instrumentation settles what is happening?

- A. End-to-end latency per request
- B. The cache read and write token counts reported with each response, compared against what the prefix should be reusing
- C. The error rate by status code
- D. Total spend by day

## Answer key

| # | Answer | Domain | Why |
| :---: | --- | --- | --- |
| 1 | B | Production Integration, Reliability, and Knowledge Grounding | Multi-tenant quota and isolation is the named control. A bigger limit without quotas is consumed by the same tenant |
| 2 | B | Production Integration, Reliability, and Knowledge Grounding | Reversibility means versioning, a traffic slice, and a measured trigger. A quiet hour and a comment are hope, not rollback |
| 3 | B | Cost and Latency Optimization at Scale | Latency work starts from the profile. A rarely called tool dominating total latency points at that tool and at parallel execution |
| 4 | B | Evaluation Engineering and Quality Assurance | Offline suites measure what you thought of; online evaluation measures what users actually send. The gap between them is the finding |
| 5 | B | Evaluation Engineering and Quality Assurance | A gate people skip is not a gate. Tiering keeps fast feedback on every change and full coverage before release |
| 6 | B | Advanced Debugging and Incident Response | Structured errors with a retryable flag let the agent reason and degrade. Raw errors, infinite retries, and silent empties all hide the fault |
| 7 | B | Runtime Guardrails and Production Security | Agent identity, least privilege, and audit logging of security-relevant actions are what make behavior provable after the fact |
| 8 | B | Agent Fleet Operations for Software Delivery | Fan-out needs decomposition by ownership and isolation; merge strategy is part of the design, not an afterthought |
| 9 | B | Production Integration, Reliability, and Knowledge Grounding | Correct retrieval with a lost qualifier is a chunking and grounding failure, diagnosed by stage rather than blamed on search |
| 10 | B | Advanced Agent Architecture and Orchestration | A cache is keyed on an unchanged prefix, so edits made ahead of it invalidate everything after; appending keeps the prefix and its saving intact |
| 11 | B | Advanced Agent Architecture and Orchestration | Durable execution means checkpointing and resumability. A retry restarts the whole task; a longer timeout does not survive a restart |
| 12 | B | Advanced Agent Architecture and Orchestration | The variance comes from fan-out the supervisor decides at runtime, so the bound has to sit on the request as a whole rather than on any one worker |
| 13 | B | Runtime Guardrails and Production Security | Private data, untrusted input and an egress path is the dangerous combination; breaking it structurally beats instructing against it |
| 14 | B | Observability and Production Monitoring | A tail concentrated in one cohort is found by segmenting, not by averages, and is addressed where that cohort's work is done |
| 15 | B | Observability and Production Monitoring | Cache behavior is reported per response in its own token counts; cost and latency show the symptom without saying whether the prefix is being matched at all |

---

## Interpreting your score

| Raw score | Reading |
| --- | --- |
| 13 to 15 | Comfortable. Review misses and book the exam |
| 10 to 12 | Close. Target the domains where you lost points, especially Production Integration and Advanced Agent Architecture |
| 7 to 9 | More study needed. The gaps here are usually operational rather than conceptual: instrument, measure, and gate something real |
| 6 or fewer | Start from the blueprint and the official exam guide, and read the Developer – Foundations guide first since its scope is assumed |

This scale is a study aid, not a predictor. The real exam reports a scaled score from 100 to 1,000 with 720 to pass, over 70 items of which 60 are scored.

---

Facts last verified against the official sources on 2026-12-16. [Study guide](README.md) · [Notes](notes.md) · [Mock exam 1](mock-exam-1.md) · [Mock exam 3](mock-exam-3.md) · [Repository index](../README.md)
