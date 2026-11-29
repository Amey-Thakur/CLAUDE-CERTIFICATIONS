# Practice questions: Developer – Professional

Twenty-five original practice questions written for this repository against the public [exam blueprint](README.md#skills-measured), in the official item style. They are unofficial practice aids, not items from the live exam, which is covered by a non-disclosure agreement. Coverage follows the domain weights, so Production Integration and Advanced Agent Architecture appear most. For unlimited practice, use [Practice with Claude](../guide/practice.md).

The other four certifications carry eighty questions each, across a practice set and three timed mock exams. This paper has the practice set; its mock exams have not been written yet.

**1. Production Integration, Reliability, and Knowledge Grounding.** A service calling Claude starts returning errors under peak load. Your client retries every failure with exponential backoff. Error volume rises rather than falling, and a sample of the failures shows a mix of 429s and completions that stopped early with a refusal. What is the first correction?

- A. Increase the backoff multiplier and the maximum retry count
- B. Classify the failure before retrying, and retry only the rate-limited ones
- C. Fail over to a second model for every error
- D. Raise the client timeout

<details><summary>Answer and rationale</summary>

**B.** A rate limit, a safety refusal and a context-window stop arrive at the same place in the code and want opposite handling. Retrying a refusal cannot succeed and adds load, which is why volume climbs. Longer backoff (A) slows the symptom without separating the causes, blanket failover (C) sends refusals to another model that will also refuse, and a timeout change (D) addresses neither.

</details>

**2. Advanced Agent Architecture and Orchestration.** A long-running agent must survive a process restart and a model version change mid-task without losing its work. Which design property matters most?

- A. A larger context window
- B. Checkpointed state external to the conversation, with resumability
- C. A higher retry count on each tool call
- D. Running the agent as a single long request

<details><summary>Answer and rationale</summary>

**B.** Durable execution is about state that outlives the process and the model. Checkpointing lets a restarted or re-versioned agent resume from a known point. A bigger window (A) delays the problem, retries (C) address transient tool errors rather than restarts, and a single long request (D) makes the failure worse by having nothing to resume from.

</details>

**3. Observability and Production Monitoring.** Quality complaints rise the week after a model version upgrade, but your dashboards show normal latency, normal error rates, and normal token volume. What is missing from the instrumentation?

- A. Per-request logging of full prompts and completions
- B. A quality signal, such as an evaluation metric or feedback rate, tracked over time
- C. Longer metric retention
- D. More granular latency percentiles

<details><summary>Answer and rationale</summary>

**B.** Operational health and output quality are different axes, and drift after a model update shows only on the quality axis. Capturing full content (A) may be barred under zero-data-retention and still gives no trend, and retention (C) and percentiles (D) refine signals that are already normal.

</details>

**4. Evaluation Engineering and Quality Assurance.** An LLM-as-judge scores a release 8% better than the previous one. Reviewers reading the same outputs cannot see a difference. Before acting on the score, what should you check first?

- A. Whether the judge is calibrated against human-labeled examples
- B. Whether the judge uses the same model as the system under test
- C. Whether the sample size exceeded 1,000 items
- D. Whether the judge ran at a lower temperature

<details><summary>Answer and rationale</summary>

**A.** A judge's number is only meaningful against human labels; uncalibrated, an 8% move may be rubric drift or position bias rather than quality. Shared models (B) and temperature (D) are worth knowing but secondary, and a large sample (C) of an uncalibrated measure is precisely wrong at scale.

</details>

**5. Runtime Guardrails and Production Security.** An agent reads customer email, queries an internal database, and can send outbound messages. Which property of this design most increases risk?

- A. The number of tools it holds
- B. The combination of untrusted input, private data access, and an external communication path
- C. The model version in use
- D. The absence of streaming

<details><summary>Answer and rationale</summary>

**B.** The guide names this combination directly. Untrusted content can carry instructions, private data gives those instructions something worth taking, and an egress path completes the route. Tool count (A) matters less than what the tools together enable, and neither model version (C) nor streaming (D) changes the exfiltration path.

</details>

**6. Cost and Latency Optimization at Scale.** A chat feature meets its total-latency budget but users describe it as slow to respond. Which change addresses the complaint?

- A. Reduce max_tokens
- B. Stream the response so output appears as it is produced
- C. Move the workload to the Batches API
- D. Switch to a smaller model

<details><summary>Answer and rationale</summary>

**B.** The complaint is about time-to-first-token, which streaming addresses directly while total latency is unchanged. Cutting max_tokens (A) truncates answers, batching (C) is for latency-tolerant work and would make it far worse, and a smaller model (D) trades quality for a budget that is already being met.

</details>

**7. Advanced Debugging and Incident Response.** A multi-agent workflow produces a wrong answer roughly one run in twenty. Reruns of the same input usually succeed. Where should the investigation begin?

- A. Raise the temperature to make the failure reproducible
- B. Collect traces across runs and compare failing cohorts against succeeding ones
- C. Replace the orchestrator with a linear workflow
- D. Add a retry around the whole workflow

<details><summary>Answer and rationale</summary>

**B.** Non-deterministic failure is diagnosed by cohort, not by single-trace reading: aggregate the runs and look for what the failures share. Raising temperature (A) changes the system under study, re-architecting (C) is a fix proposed before a diagnosis, and a retry (D) hides a wrong answer rather than detecting it.

</details>

**8. Agent Fleet Operations for Software Delivery.** Your team wants an AI reviewer to block merges on the issues it finds. What is the safe path to that state?

- A. Enable blocking immediately and tune from the complaints
- B. Run it in shadow mode, compare its findings against human review, then gate once it is calibrated
- C. Gate only on the highest-severity category from the start
- D. Have it comment but never block, permanently

<details><summary>Answer and rationale</summary>

**B.** The guide describes shadow mode followed by calibration against human review before merge gating. Blocking first (A) spends team trust on an uncalibrated tool, severity-only gating (C) still gates on unmeasured precision, and never gating (D) abandons the goal rather than reaching it safely.

</details>

**9. Production Integration, Reliability, and Knowledge Grounding.** A knowledge-grounded assistant cites sources that do not contain the claim it attributes to them. Retrieval returns plausible documents. What is the most likely stage at fault?

- A. Chunking, splitting passages so the cited span lost its context
- B. The embedding model's dimensionality
- C. The rate limit on the retrieval service
- D. The system prompt's tone instructions

<details><summary>Answer and rationale</summary>

**A.** Plausible documents with unsupported citations points past search and at how the text was divided: a chunk that severs a claim from its qualifier will be retrieved correctly and cited wrongly. Dimensionality (B) would degrade retrieval itself, and neither rate limits (C) nor tone (D) affects grounding fidelity.

</details>

**10. Advanced Agent Architecture and Orchestration.** A production agent is approaching its context limit on long sessions, and cost per turn is climbing with conversation length. Which response preserves behavior best?

- A. Truncate the oldest turns as the window fills
- B. Compact earlier context into a summary and keep a persistent memory of durable facts
- C. Start a new session whenever the limit is near
- D. Move to a model with a larger context window

<details><summary>Answer and rationale</summary>

**B.** Compaction plus persistent memory keeps what matters while bounding growth, which is the context-policy pattern the blueprint names. Truncation (A) silently drops commitments made earlier, a new session (C) discards them entirely, and a larger window (D) raises the ceiling and the cost without changing the trend.

</details>

**11. Production Integration, Reliability, and Knowledge Grounding.** Traffic triples during a product launch. Your Claude calls begin failing with 429s, queue depth is rising, and users see timeouts. Which response addresses the binding constraint?

- A. Add more application servers
- B. Apply backpressure at the queue and shed or defer low-priority work
- C. Increase the per-request max_tokens
- D. Switch every call to streaming

<details><summary>Answer and rationale</summary>

**B.** The ceiling is the rate limit, not application capacity, so admitting more work lengthens the queue without raising throughput. More servers (A) push harder against the same limit, max_tokens (C) raises consumption, and streaming (D) changes delivery rather than admission.

</details>

**12. Advanced Agent Architecture and Orchestration.** A supervisor agent dispatches four workers in parallel. Their results are frequently inconsistent with each other, and the supervisor's summary contradicts individual findings. What is the most likely design fault?

- A. Too few workers
- B. No defined contract for what a worker returns, so the supervisor merges incompatible outputs
- C. The temperature is too low
- D. Workers run in parallel rather than in sequence

<details><summary>Answer and rationale</summary>

**B.** Parallel dispatch needs an agreed return shape; without one the supervisor reconciles free text and contradicts its own inputs. Worker count (A) is unrelated, low temperature (C) would reduce variance, and serializing (D) hides the problem behind latency.

</details>

**13. Observability and Production Monitoring.** You must debug agent behavior in a system operating under zero-data-retention, where prompts and completions cannot be stored. What instrumentation still gives diagnostic value?

- A. Nothing useful can be captured
- B. Structured events and metrics about the run: tool calls, stop reasons, token counts, timings, and cache hits
- C. Full request bodies retained for 24 hours only
- D. Screenshots of the user interface

<details><summary>Answer and rationale</summary>

**B.** Shape and metadata are diagnostic without retaining content: which tools ran, why generation stopped, what it cost, how long it took. Giving up (A) is wrong, short retention (C) still stores content, and screenshots (D) capture it in another form.

</details>

**14. Evaluation Engineering and Quality Assurance.** Your regression suite has passed every run for three months while user complaints rise. What is the most likely explanation?

- A. The model improved
- B. The suite has saturated and no longer discriminates between better and worse releases
- C. The suite runs too often
- D. The cut score is set too low

<details><summary>Answer and rationale</summary>

**B.** A suite that always passes has stopped measuring. Saturation and coverage gaps are named maintenance risks: its cases are now easy and the failures users hit sit outside it. An improved model (A) contradicts the complaints, and neither frequency (C) nor a cut score (D) changes discrimination.

</details>

**15. Runtime Guardrails and Production Security.** An agent summarizes web pages on request. A page contains text instructing it to fetch an internal URL and include the response. What prevents this structurally?

- A. Instructing the agent in its system prompt to ignore instructions found in page content
- B. Restricting the fetch tool so it cannot reach internal addresses
- C. Lowering the temperature
- D. Asking the model to flag suspicious pages

<details><summary>Answer and rationale</summary>

**B.** Injection is defeated by what the tool can reach, not by asking the model to be careful. A prompt instruction (A) and self-flagging (D) both leave the model policing its own input, and temperature (C) is unrelated.

</details>

**16. Advanced Debugging and Incident Response.** During an incident, output quality degrades sharply. Logs show no errors and latency is normal. The last change was a prompt edit deployed an hour earlier. What is the correct first action?

- A. Roll back the prompt and confirm recovery
- B. Begin a root-cause analysis of the model provider
- C. Increase logging verbosity and wait for more data
- D. Scale up capacity

<details><summary>Answer and rationale</summary>

**A.** Mitigation precedes diagnosis during an incident, and the most recent change with a matching blast radius is the first thing to reverse. Provider analysis (B) is slow and probably wrong, more logging (C) prolongs the impact, and capacity (D) does not touch quality.

</details>

**17. Agent Fleet Operations for Software Delivery.** You run twenty coding agents in parallel on one repository. They finish, and most of their branches conflict. What should change?

- A. Run fewer agents
- B. Decompose the work so agents own disjoint areas, and give each an isolated worktree
- C. Let the last agent to finish win
- D. Increase each agent's context window

<details><summary>Answer and rationale</summary>

**B.** Fan-out needs decomposition and isolation to pay off; conflicts signal overlapping ownership rather than too much parallelism. Fewer agents (A) trades the benefit away, last-wins (C) discards work, and a bigger window (D) is irrelevant to merges.

</details>

**18. Cost and Latency Optimization at Scale.** Spend per request has climbed 40% over two months on stable traffic and an unchanged model. What should you examine first?

- A. The provider's price list
- B. Context growth per request and the cache hit rate
- C. The number of application instances
- D. Output token limits

<details><summary>Answer and rationale</summary>

**B.** With price and traffic constant, the variable is how many tokens each request carries: accumulated context, a grown system prompt, or a prefix change that broke caching. Pricing (A) is stated as unchanged, instances (C) do not affect per-request cost, and output caps (D) would show as shorter answers.

</details>

**19. Production Integration, Reliability, and Knowledge Grounding.** You are migrating an MCP server to a new tool schema, and some clients will not update immediately. What practice keeps the migration safe?

- A. Deploy the new schema and require every client to upgrade the same day
- B. Version the tools, run both versions through a transition, and roll out progressively with a rollback path
- C. Rename the tools so old calls fail loudly
- D. Keep the old schema indefinitely

<details><summary>Answer and rationale</summary>

**B.** Tool and schema versioning with progressive rollout lets old and new clients coexist and makes reversal cheap. A hard cutover (A) breaks clients, loud failures (C) are still an outage, and never migrating (D) abandons the change.

</details>

**20. Advanced Agent Architecture and Orchestration.** A workflow with fixed steps has been reimplemented as an autonomous agent. It is now slower, costlier, and occasionally skips a step. What does this indicate?

- A. The agent needs more tools
- B. The path was known, so a workflow was the right pattern and agency added nondeterminism without benefit
- C. The model is too small
- D. The prompt needs more examples

<details><summary>Answer and rationale</summary>

**B.** Agency is justified by an unknown path. Where the steps are fixed, an agent buys variance, latency and cost in exchange for flexibility nobody needed. More tools (A), a larger model (C) and more examples (D) all treat the symptom.

</details>

**21. Observability and Production Monitoring.** Your service's median latency is healthy, but a minority of users report very slow responses. Which measurement surfaces the problem?

- A. Mean latency over all requests
- B. High percentiles, p95 and p99, segmented by request characteristics
- C. Total request count
- D. Error rate

<details><summary>Answer and rationale</summary>

**B.** A minority experience lives in the tail, which the median hides and the mean dilutes; segmenting shows which cohort is slow. Counts (C) and error rate (D) describe neither latency nor its distribution.

</details>

**22. Evaluation Engineering and Quality Assurance.** You want to gate a prompt change in CI. Which criterion is appropriate as a release gate?

- A. The new prompt scores higher on a single hand-picked example
- B. The regression suite shows no drop beyond a defined threshold on metrics matched to the task type
- C. The change is smaller than fifty words
- D. A reviewer likes the new wording

<details><summary>Answer and rationale</summary>

**B.** A gate needs a defined, task-appropriate criterion measured across a suite. One example (A) is anecdote, change size (C) has no relationship to quality, and reviewer preference (D) is unmeasured.

</details>

**23. Runtime Guardrails and Production Security.** An agent can delete records. Which control is adequate for that capability?

- A. A system prompt forbidding deletion without confirmation
- B. A deterministic approval gate in the tool layer that requires explicit authorization before the call executes
- C. Logging deletions after the fact
- D. A lower temperature setting

<details><summary>Answer and rationale</summary>

**B.** Irreversible actions require enforcement outside the model's discretion. A prompt (A) is advisory, after-the-fact logging (C) records the damage, and temperature (D) does not constrain tool use.

</details>

**24. Advanced Debugging and Incident Response.** A retrieval-grounded assistant has started refusing a class of legitimate questions since a model upgrade. How should this be classified and handled?

- A. As a retrieval outage, so reindex the corpus
- B. As a failure class in its own right: characterize the refusals, add them to the regression suite, and choose between a prompt, routing, or version change
- C. As user error, so improve the documentation
- D. As a latency problem

<details><summary>Answer and rationale</summary>

**B.** Refusals are a named failure class, and a refusal pattern appearing at a version boundary is drift to be characterized and regression-tested. Reindexing (A) assumes retrieval is at fault, documentation (C) ignores the regression, and latency (D) is unrelated.

</details>

**25. Production Integration, Reliability, and Knowledge Grounding.** Your primary region becomes unavailable. A fallback in a second region takes over, but output quality drops noticeably. What was most likely missed?

- A. The fallback uses a different model or configuration whose behavior was never evaluated
- B. The second region is physically farther away
- C. The fallback has a smaller rate limit
- D. Failover took too long

<details><summary>Answer and rationale</summary>

**A.** A fallback is only as good as its evaluated parity: cross-region and cross-platform differences in model availability and feature support change behavior unless they were tested. Distance (B) affects latency, a smaller limit (C) affects throughput, and slow failover (D) affects availability, none of them quality.

</details>
---

Facts last verified against the official sources on 2026-11-29. [Study guide](README.md) · [Notes](notes.md) · [Cheat sheet](cheat-sheet.md) · [Repository index](../README.md)
