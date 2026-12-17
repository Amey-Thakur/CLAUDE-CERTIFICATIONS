# Mock exam 2: Developer – Professional

A second timed practice exam in the official style, with no questions shared with [mock exam 1](mock-exam-1.md). Domains are hidden and the answers sit at the end. Original questions written against the public [blueprint](README.md#skills-measured); not items from the live exam, which is covered by a non-disclosure agreement.

<!-- mock-conditions:start -->

**How to take it.** 15 questions, 26 minutes, closed book: no notes, no documentation, no Claude. That budget is the real paper's own pace, 70 items in 120 minutes, which is 103 seconds an item. Its mix follows the published blueprint to within one item in each domain. Answer every question, since unanswered items score zero. Score yourself with the [key](#answer-key) and the [readiness table](#interpreting-your-score) afterwards.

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

**10.** A long-running agent must survive a process restart and a model version change mid-task without redoing completed work. What does that require of its design?

- A. A larger context window so the whole task fits in one request
- B. Durable execution: state and completed steps recorded outside the process, so a new process resumes from the last checkpoint
- C. Pinning the model version indefinitely
- D. Retrying the task from the start on any interruption

**11.** A long-running agent must survive a deployment that restarts its process mid-task. What property makes that safe?

- A. A retry wrapper around the whole task
- B. Checkpointed state with resumability, so the task restarts from its last durable point
- C. A longer request timeout
- D. Running the agent on a dedicated host

**12.** An evaluation shows a 2% improvement. Your sample is 50 cases. What is the correct conclusion?

- A. Ship it; 2% is 2%
- B. The result is within noise at that sample size; increase the sample or treat it as inconclusive
- C. Revert, since 2% is too small to matter
- D. Re-run until the number is larger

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

**15.** A production agent mis-routed three hundred support tickets over a weekend because a tool began returning stale data. The team has written a postmortem, held a review, and apologized to the affected customers. The same class of fault could recur next month and nothing in place would catch it any sooner. What converts the incident into prevention?

- A. A postmortem document recording what happened, why it happened, and what the team concluded from working through it.
- B. Regression evaluations covering the failure, plus monitoring that would have caught it earlier than a weekend of mis-routing did.
- C. A team meeting to walk through the timeline, so that everyone involved shares the same understanding of what occurred.
- D. An apology to the affected customers, which begins to restore the trust the incident cost the team with them.

---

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
| 10 | B | Advanced Agent Architecture and Orchestration | Durability is checkpointed state outside the process; pinning a version defers the problem and restarting discards the work |
| 11 | B | Advanced Agent Architecture and Orchestration | Durable execution means checkpointing and resumability. A retry restarts the whole task; a longer timeout does not survive a restart |
| 12 | B | Evaluation Engineering and Quality Assurance | A small sample cannot resolve a small difference. Re-running until the number looks good is the failure mode to avoid |
| 13 | B | Runtime Guardrails and Production Security | Private data, untrusted input and an egress path is the dangerous combination; breaking it structurally beats instructing against it |
| 14 | B | Observability and Production Monitoring | A tail concentrated in one cohort is found by segmenting, not by averages, and is addressed where that cohort's work is done |
| 15 | B | Advanced Debugging and Incident Response | The named output of an incident is regression coverage and monitoring. A document alone does not prevent recurrence |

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
