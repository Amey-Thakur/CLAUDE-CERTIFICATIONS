# Practice questions: Developer – Professional

Fifty-nine original practice questions written for this repository against the public [exam blueprint](README.md#skills-measured), in the official item style. They are unofficial practice aids, not items from the live exam, which is covered by a non-disclosure agreement. Coverage follows the domain weights, so Production Integration and Advanced Agent Architecture appear most. For unlimited practice, use [Practice with Claude](../guide/practice.md).

Three timed mock exams accompany these: [mock exam 1](mock-exam-1.md), [2](mock-exam-2.md) and [3](mock-exam-3.md), fifteen questions each with domains hidden.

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

**26. Production Integration, Reliability, and Knowledge Grounding.** A workflow calls Claude, and on a successful completion it creates a support ticket and emails the customer. A transient network error after the model responds causes your client to retry the whole step. Customers report duplicate tickets and duplicate emails. What is the correct fix?

- A. Stop retrying the step
- B. Make the side effects idempotent, keyed on an identifier decided before the call
- C. Retry only on 429 and 529
- D. Increase the client timeout so the error does not occur

<details><summary>Answer and rationale</summary>

**B.** The duplicate is caused by replaying effects, not by the model. A key chosen before the request, carried through the ticket creation and the send, lets the second attempt recognize work already done and skip it. Removing retries (A) trades duplicates for lost work on every transient failure. Narrowing the retry class (C) helps with refusals and context stops but does nothing here, because the failure genuinely was transient and the retry was correct. A longer timeout (D) changes how often this happens, not what happens when it does.

</details>

**27. Production Integration, Reliability, and Knowledge Grounding.** A report generator asks for a long document in one call. It works in testing and fails in production with a request timeout before any content is returned. What is the appropriate change?

- A. Stream the response
- B. Lower `max_tokens` until the call fits
- C. Add a retry around the call
- D. Move the call to a background queue and poll it

<details><summary>Answer and rationale</summary>

**A.** A non-streaming request holds the connection until the whole completion exists, so a long generation can exceed a request timeout even when the model is working normally. Streaming returns tokens as they are produced, which keeps the connection active and lets the client assemble the document. Truncating the output (B) makes the call fit by making the deliverable wrong. A retry (C) repeats a request that will time out again. A queue (D) is a reasonable architecture for very large batches, but it is a larger change than the problem requires and does not address a single long interactive generation.

</details>

**28. Production Integration, Reliability, and Knowledge Grounding.** Overnight you must classify two million documents. There is no user waiting, and the work must not consume the rate limit your interactive traffic depends on. What fits best?

- A. The interactive endpoint with a high concurrency setting
- B. Batch processing, with results collected when the job completes
- C. The interactive endpoint, throttled to a fixed requests-per-second
- D. A smaller model on the interactive endpoint

<details><summary>Answer and rationale</summary>

**B.** Asynchronous batch processing exists for exactly this shape of work: large, latency-insensitive, and better kept off the path that serves users. Flooding the interactive endpoint (A) is the behavior that starves live traffic. Throttling it (C) protects users but still spends the interactive budget and takes far longer. A smaller model (D) is a cost decision that leaves the contention problem untouched.

</details>

**29. Production Integration, Reliability, and Knowledge Grounding.** A grounded assistant answers correctly about policies that have not changed in a year and confidently wrong about one changed last week. Retrieval returns documents, and they are the right documents, in their previous version. What is the defect?

- A. The chunking strategy
- B. The index is stale relative to the source of truth
- C. The embedding model
- D. The system prompt does not instruct the model to check dates

<details><summary>Answer and rationale</summary>

**B.** The retrieval layer is doing its job against the corpus it holds; the corpus is behind. Until reindexing is tied to document updates, the assistant will keep answering accurately from superseded text, which is the most expensive kind of wrong because it reads as correct. Chunking (A) and the embedding model (C) affect which passages come back, not how old they are. Telling the model to check dates (D) cannot help when the only dates it can see belong to the old version.

</details>

**30. Production Integration, Reliability, and Knowledge Grounding.** You need every claim in a generated summary to be checkable against its source. What makes verification practical in production rather than aspirational?

- A. Asking the model in the prompt to cite its sources
- B. Requiring a structured output in which each claim carries the identifier of the retrieved passage it came from, then validating those identifiers
- C. Logging the retrieved passages alongside the completion
- D. Raising the retrieval count so more evidence is in context

<details><summary>Answer and rationale</summary>

**B.** Verification needs a machine-checkable link, and a schema that pairs each claim with a passage identifier gives you one: the identifier either exists in what you retrieved or it does not, and that check runs on every response without a human reading it. Asking for citations in prose (A) produces citations that look right and sometimes name passages that were never retrieved. Logging the passages (C) supports an investigation after a complaint but blocks nothing. More evidence (D) changes what the model can ground on, not whether you can confirm that it did.

</details>

**31. Production Integration, Reliability, and Knowledge Grounding.** Your client requests a strict JSON object. One response comes back with a `stop_reason` of `max_tokens`, and the parse fails. What is the right handling?

- A. Treat the truncation as a parse error and surface it to the user
- B. Detect the stop reason, and treat a truncated structured response as a failure to retry with a larger budget rather than as data
- C. Repair the JSON by appending closing braces
- D. Retry the identical request unchanged

<details><summary>Answer and rationale</summary>

**B.** The stop reason tells you precisely why the object is malformed, which separates a budget problem from a model that produced bad structure. Acting on it, by retrying with room to finish, fixes the cause. Surfacing a raw parse error (A) hides a known and recoverable condition behind a confusing message. Appending braces (C) manufactures a syntactically valid object whose content is still cut off, which is worse than a clean failure because it parses. An unchanged retry (D) will truncate at the same place.

</details>

**32. Production Integration, Reliability, and Knowledge Grounding.** An integration must serve two deployments: one where completions can be retained for debugging and one where they cannot. What belongs in the design from the start?

- A. Two separate codebases
- B. Retention as a configuration of the deployment, with every diagnostic path written to work without content
- C. A flag that disables logging entirely in the restricted deployment
- D. Content logging with redaction applied before it is written

<details><summary>Answer and rationale</summary>

**B.** If diagnostics only work when prompts and completions can be stored, the restricted deployment is debuggable only by breaking its own constraint. Designing the diagnostic path around identifiers, token counts, stop reasons, tool call sequences and timings means both deployments share one implementation and one set of tools. Two codebases (A) double the work and drift. Disabling logging outright (C) leaves that deployment with nothing to investigate. Redaction (D) is useful in general but still produces stored content, which is the thing the restricted deployment cannot have.

</details>

**33. Advanced Agent Architecture and Orchestration.** A research agent must read forty documents and produce one synthesis. Reading them all in its own context exhausts the window before synthesis begins. What is the better structure?

- A. Summarize each document in a subagent with its own context, and synthesize from the summaries
- B. Increase the context window and read all forty
- C. Read the documents in batches, discarding earlier batches
- D. Rank the documents and read only the top five

<details><summary>Answer and rationale</summary>

**A.** Delegating each document to a context that exists only to read it keeps the expensive detail out of the synthesizing context, and the synthesizer receives forty compact inputs instead of forty documents. Reading everything in one window (B) runs into the same wall at a higher cost and offers no path when the corpus grows. Discarding batches (C) loses exactly what synthesis needs. Reading five (D) answers a different, narrower question and silently drops coverage the task asked for.

</details>

**34. Advanced Agent Architecture and Orchestration.** An agent calls the same expensive tool with the same arguments several times within a single task. What is the appropriate change?

- A. Remove the tool and inline its data in the prompt
- B. Cache tool results within the task, keyed on the tool and its arguments
- C. Instruct the agent not to repeat tool calls
- D. Reduce the number of turns the agent is allowed

<details><summary>Answer and rationale</summary>

**B.** Repeated identical calls are a property of how agents explore, and a cache keyed on the call makes the repetition cheap instead of forbidding it. Inlining the data (A) defeats the point of a tool whose results depend on arguments. An instruction (C) is a request, not a guarantee, and the agent repeats the call precisely when it has lost track of having made it. Capping turns (D) limits the damage by limiting the work.

</details>

**35. Advanced Agent Architecture and Orchestration.** An agent that plans, acts and replans occasionally loops: it revises the plan indefinitely without converging. What belongs in the loop?

- A. A higher temperature so it tries different plans
- B. An explicit termination condition, with a bound on iterations and a defined outcome when the bound is reached
- C. A larger model
- D. A longer system prompt describing the goal

<details><summary>Answer and rationale</summary>

**B.** A loop that can replan needs a defined way to stop, and the stop has to produce something: a result, a partial result, or an escalation. Without it, the only limit is a timeout or a budget, and the user sees neither an answer nor a failure. Temperature (A) varies the plans without making any of them final. A larger model (C) loops more expensively. A longer prompt (D) describes the destination without bounding the search.

</details>

**36. Advanced Agent Architecture and Orchestration.** Four workers run in parallel and each writes results into shared state. Occasionally one worker's output overwrites another's. What fixes it structurally?

- A. Run the workers sequentially
- B. Give each worker its own output slot and merge once all have returned
- C. Add a retry when a write is lost
- D. Have each worker read the state before writing

<details><summary>Answer and rationale</summary>

**B.** Parallel writers contending for one location is the defect; giving each a slot it alone owns removes the contention rather than coordinating it, and the merge happens where the results are all present. Running sequentially (A) fixes correctness by discarding the parallelism you chose. A retry (C) requires detecting a lost write, which this design cannot do reliably. Read-then-write (D) is the classic race: two workers can both read the old value.

</details>

**37. Advanced Agent Architecture and Orchestration.** An agent performs a sequence of steps, one of which is irreversible. Where does human approval belong?

- A. At the end, reviewing everything the agent did
- B. Immediately before the irreversible step, with the agent blocked until it is answered
- C. At the start, approving the plan
- D. On a sample of runs, for audit

<details><summary>Answer and rationale</summary>

**B.** Approval is only a control if it precedes the thing it controls and the agent cannot proceed without it. Reviewing afterwards (A) is a record of an action already taken. Approving the plan (C) approves an intention, and agents revise plans mid-run, which is how an approved plan produces an unapproved action. Sampling (D) measures behavior across runs and leaves the individual irreversible step unguarded.

</details>

**38. Advanced Agent Architecture and Orchestration.** A task needs careful multi-step reasoning over information the model already holds in context. The current design decomposes it across several tool-calling turns, and accuracy is poor at the handoffs. What is worth trying first?

- A. More tools, each smaller
- B. Letting the model reason over the whole problem in one turn, with a reasoning budget, instead of splitting it across turns
- C. A second agent to check the first
- D. Repeating the task and taking the majority answer

<details><summary>Answer and rationale</summary>

**B.** Decomposition costs context at every boundary, and when the information is already present the handoffs are pure loss. Letting the model work the problem in one place, with room to reason, removes the boundaries that are causing the errors. More tools (A) adds boundaries. A checker (C) and majority voting (D) both raise cost to detect errors that a better structure would not produce, and they are the right answers to a different problem.

</details>

**39. Observability and Production Monitoring.** Tracing every agent run at full detail has made your observability bill comparable to your inference bill. What preserves diagnostic value at a fraction of the volume?

- A. Trace a random percentage of runs
- B. Keep summary telemetry for every run and full detail for runs that fail, are slow, or are flagged
- C. Shorten the retention period
- D. Trace only the first tool call of each run

<details><summary>Answer and rationale</summary>

**B.** The runs worth reading in detail are the abnormal ones, and they are identifiable as they happen. Recording cheap signals for everything preserves the aggregates and the ability to find a specific run, while full traces are spent where an engineer will actually look. Uniform sampling (A) discards the rare failure you most need, because rare events are exactly what a percentage misses. Shorter retention (C) keeps the volume and loses the history. Truncating each trace (D) keeps every run and makes none of them diagnosable.

</details>

**40. Observability and Production Monitoring.** A customer reports a specific bad answer from last Tuesday. Your logs hold every request, and you cannot find theirs. What was missing from the design?

- A. Longer retention
- B. An identifier generated per request, returned to the client and recorded on every span of that request
- C. More verbose logging
- D. Per-customer log separation

<details><summary>Answer and rationale</summary>

**B.** Finding one run among millions requires a handle the user can give you, and that means the identifier has to reach the client and appear on everything the request touched. Retention (A) is not the problem when the record exists and cannot be located. Verbosity (C) makes the haystack larger. Per-customer separation (D) narrows the search to one customer's traffic, which still leaves every request that customer made.

</details>

**41. Observability and Production Monitoring.** Your alerts fire on error rate and latency. A prompt change shipped that doubled tokens per request; nothing alerted, and you learned about it from the invoice. What should be monitored?

- A. Deploy frequency
- B. Token usage per request, alerted on a change in its distribution rather than a total
- C. The monthly spend total
- D. Request volume

<details><summary>Answer and rationale</summary>

**B.** Cost in this system is tokens, and the unit that reveals a regression is tokens per request, because it isolates the change from traffic. Watching its distribution catches a shift on the day it ships. Deploy frequency (A) says nothing about consumption. A monthly total (C) is the invoice you already got. Request volume (D) was flat, which is exactly why it stayed quiet.

</details>

**42. Evaluation Engineering and Quality Assurance.** Your evaluation set was assembled from production traffic, and some of those same cases were used while iterating on the prompt. Scores are high and rising. What is the risk?

- A. The set is too small
- B. The cases used during iteration no longer measure generalization, and the score is partly a measure of fitting them
- C. The judge is biased
- D. The cases are too easy

<details><summary>Answer and rationale</summary>

**B.** A case you tuned against stops being a test of unseen behavior; it becomes part of the training loop in all but name, and the score it contributes is optimistic. The remedy is a holdout that iteration never touches. Size (A), judge bias (C) and difficulty (D) are real concerns in their own right, but none of them explains why a score computed on cases you optimized against should be trusted less than it looks.

</details>

**43. Runtime Guardrails and Production Security.** An agent uses one database credential that can read and write every table, because that was simplest to configure. Security asks you to reduce the blast radius without redesigning the agent. What is the most effective single change?

- A. Rotate the credential more often
- B. Issue the agent a credential scoped to the tables and operations its tools actually require
- C. Log every query the agent runs
- D. Require approval for queries the agent generates

<details><summary>Answer and rationale</summary>

**B.** Blast radius is defined by what the credential permits, so narrowing the grant to the tools' real needs shrinks it directly and keeps working if the agent is compromised or confused. Rotation (A) shortens the life of a credential that is over-permissioned the whole time it exists. Logging (C) tells you afterwards what a broad credential was used for. Per-query approval (D) is heavy, and a human asked to approve generated SQL all day approves it.

</details>

**44. Runtime Guardrails and Production Security.** An assistant answers from internal records and its replies are sent to external recipients. What control belongs on the way out?

- A. A system prompt instructing the model never to reveal internal data
- B. A check on the outbound content for the categories that must not leave, applied before it is sent
- C. Restricting which records retrieval can return
- D. Human review of every reply

<details><summary>Answer and rationale</summary>

**B.** The boundary that matters is egress, and a check applied there is the only one that sees what is actually about to be sent, whatever path produced it. An instruction (A) is guidance the model follows most of the time and prompt injection exists to subvert. Restricting retrieval (C) is sound defense in depth but cannot cover what the model infers or what a user supplies. Reviewing everything (D) does not scale and degrades to approval by habit.

</details>

**45. Runtime Guardrails and Production Security.** A misconfigured loop caused an agent to call an outbound messaging tool nine hundred times in four minutes. The messages were individually legitimate. What control would have contained it?

- A. A stricter prompt about when to message
- B. A rate limit and a per-run cap on that tool, enforced outside the model
- C. A confirmation before the first message
- D. Alerting when message volume is unusual

<details><summary>Answer and rationale</summary>

**B.** A limit enforced in the harness holds regardless of what the model decides, which is the property you need when the model is the thing malfunctioning. A prompt (A) is advice to the component that failed. A confirmation on the first message (C) authorizes the run and then stands aside for the other eight hundred and ninety-nine. An alert (D) tells you it happened, which is valuable and is not containment.

</details>

**46. Advanced Debugging and Incident Response.** Quality dropped after a release that changed the prompt, upgraded the model and refreshed the retrieval index together. What is the fastest route to the cause?

- A. Revert the whole release and investigate offline
- B. Re-run a fixed evaluation set against each change in isolation
- C. Inspect traces from the failing requests
- D. Ask the model to explain its answers

<details><summary>Answer and rationale</summary>

**B.** Three simultaneous changes produce one symptom, and the only way to attribute it is to vary one at a time against the same cases. That is a few evaluation runs and it ends with an answer. Reverting (A) restores service, which may well be right operationally, but it leaves you with no diagnosis and three suspects. Traces (C) show what happened in a request without telling you which change caused it. Asking the model (D) yields a plausible narrative, not a cause.

</details>

**47. Advanced Debugging and Incident Response.** A tool returns a partial result on failure instead of raising, and the agent's retry layer treats it as success. Users see confidently wrong answers built on half the data. What is the right correction?

- A. Increase the retry count
- B. Make the tool signal failure explicitly, and have the agent treat an incomplete result as an error rather than as data
- C. Tell the agent in the prompt to check result completeness
- D. Log the partial results for review

<details><summary>Answer and rationale</summary>

**B.** A component that reports success while returning incomplete data makes every layer above it wrong, and no amount of handling above can reconstruct what it did not say. Fixing the contract at the source lets the retry layer and the agent behave correctly. More retries (A) repeat a call that already looks successful. Asking the model to notice (C) requires it to infer completeness it has no way to establish. Logging (D) records the problem.

</details>

**48. Advanced Debugging and Incident Response.** Long sessions begin behaving as though the system prompt were absent: the format drifts and constraints are ignored. Short sessions are fine. What should you check first?

- A. Whether temperature changed
- B. Whether history trimming is dropping the earliest messages, the system prompt among them
- C. Whether the model version changed
- D. Whether the user is contradicting the instructions

<details><summary>Answer and rationale</summary>

**B.** Behavior that degrades with conversation length and not otherwise points at what length changes, and a trimming strategy that removes the oldest messages removes the instructions first. The symptom is then exactly "as though the system prompt were absent", because it is. Temperature (A) and a version change (C) would affect short sessions too. A contradicting user (D) is possible and would not correlate so cleanly with length.

</details>

**49. Agent Fleet Operations for Software Delivery.** Agents in your fleet run tests, and failures are increasingly attributed to the wrong agent because several share a checkout. What is the structural fix?

- A. Run one agent at a time
- B. Give every agent an isolated working copy, so its changes and its test run belong to it alone
- C. Re-run the failing tests to confirm
- D. Have agents tag their commits

<details><summary>Answer and rationale</summary>

**B.** Shared mutable state is why attribution fails: an agent's test run observes other agents' edits. An isolated copy per agent makes each result a statement about that agent's change. Serializing (A) restores attribution by removing the parallelism. Re-running (C) re-measures a contaminated environment. Tagging commits (D) labels the output of a run whose inputs were already mixed.

</details>

**50. Agent Fleet Operations for Software Delivery.** Finance asks which teams are responsible for the growth in agent spend. Your usage data is a single aggregate. What makes the question answerable?

- A. A monthly report of total tokens
- B. Separate API keys or a usage dimension per team or repository, recorded with each request
- C. Sampling runs and extrapolating
- D. Asking each team to estimate its usage

<details><summary>Answer and rationale</summary>

**B.** Attribution has to be captured at the time of the request; it cannot be recovered from an aggregate afterwards. A per-team key or a tagged dimension makes every later question a query rather than an investigation. A total (A) is the aggregate you already have. Extrapolating from samples (C) gives a number with no accountability behind it. Estimates (D) are not measurements.

</details>

**51. Agent Fleet Operations for Software Delivery.** An agent-authored change passed review and shipped, and is now causing a production problem. What matters most for recovery?

- A. That the agent can explain its reasoning
- B. That the change is small, independently revertable, and traceable to the run that produced it
- C. That a human approved it
- D. That the tests covering it were written by a human

<details><summary>Answer and rationale</summary>

**B.** Recovery is a property of the change, not of its author: a small, self-contained commit can be reverted without unpicking unrelated work, and a link back to the run tells you what else that run touched. An explanation (A) helps the post-mortem after service is restored. Approval (C) already happened and did not prevent this. Who wrote the tests (D) bears on whether the problem is caught next time, not on undoing it now.

</details>

**52. Cost and Latency Optimization at Scale.** Your cost model shows that 80% of spend comes from one high-volume, low-complexity endpoint. What is the first lever?

- A. Negotiate a discount
- B. Route that endpoint to a smaller model and verify quality against an evaluation before and after
- C. Reduce traffic to the endpoint
- D. Increase the cache TTL

<details><summary>Answer and rationale</summary>

**B.** Routing by complexity is the fleet-level lever, and it is only safe when quality is measured either side of the change.

</details>

**53. Agent Fleet Operations for Software Delivery.** Two agents in a fleet each open a pull request touching the same configuration file. Both pass CI independently. What is missing?

- A. Branch protection
- B. Fleet-level awareness: conflict detection across in-flight work, and a merge sequencing policy
- C. A second reviewer
- D. A longer CI timeout

<details><summary>Answer and rationale</summary>

**B.** Independently green CI is exactly the fleet failure mode: correctness in isolation, conflict in aggregate.

</details>

**54. Evaluation Engineering and Quality Assurance.** After a prompt change passes CI, production quality drops for one customer segment only. What does this most likely reveal?

- A. The prompt change was wrong for everyone
- B. The evaluation suite lacks coverage of that segment's cases
- C. The CI runner is misconfigured
- D. The customer segment is using an older client

<details><summary>Answer and rationale</summary>

**B.** A gate that passed while production regressed for one segment is a coverage gap in the suite, not a CI fault.

</details>

**55. Cost and Latency Optimization at Scale.** Your service meets its p95 latency target, but the first visible output takes four seconds. Users call it unresponsive. What do you change?

- A. Reduce the model's max_tokens
- B. Stream the response and, if the delay is upstream, shorten or cache the prefix that precedes generation
- C. Move to batch processing
- D. Add more application servers

<details><summary>Answer and rationale</summary>

**B.** The complaint is time-to-first-token, distinct from total latency. Streaming addresses it, and a shorter or cached prefix addresses its cause.

</details>

**56. Evaluation Engineering and Quality Assurance.** An evaluation shows a 2% improvement. Your sample is 50 cases. What is the correct conclusion?

- A. Ship it; 2% is 2%
- B. The result is within noise at that sample size; increase the sample or treat it as inconclusive
- C. Revert, since 2% is too small to matter
- D. Re-run until the number is larger

<details><summary>Answer and rationale</summary>

**B.** A small sample cannot resolve a small difference. Re-running until the number looks good is the failure mode to avoid.

</details>

**57. Advanced Debugging and Incident Response.** A production agent mis-routed three hundred support tickets over a weekend because a tool began returning stale data. The team has written a postmortem, held a review, and apologized to the affected customers. The same class of fault could recur next month and nothing in place would catch it any sooner. What converts the incident into prevention?

- A. A postmortem document recording what happened, why it happened, and what the team concluded from working through it.
- B. Regression evaluations covering the failure, plus monitoring that would have caught it earlier than a weekend of mis-routing did.
- C. A team meeting to walk through the timeline, so that everyone involved shares the same understanding of what occurred.
- D. An apology to the affected customers, which begins to restore the trust the incident cost the team with them.

<details><summary>Answer and rationale</summary>

**B.** The named output of an incident is regression coverage and monitoring. A document alone does not prevent recurrence.

</details>

**58. Agent Fleet Operations for Software Delivery.** A nightly agent runs unattended against a goal and occasionally takes an action nobody expected. What should be added before it runs again?

- A. A longer prompt explaining expectations
- B. Checkpointing, escalation and notification design, with a bounded set of permitted actions
- C. A larger model
- D. A daily summary email

<details><summary>Answer and rationale</summary>

**B.** Unattended operation needs checkpointing, escalation, notification and bounded permissions. A longer prompt is not a boundary.

</details>

**59. Cost and Latency Optimization at Scale.** Your cache hit rate dropped from 85% to 12% after a release. Spend rose accordingly. What most likely changed?

- A. Traffic doubled
- B. Something variable moved into the cached prefix, so the prefix is no longer stable
- C. The provider disabled caching
- D. The model version changed

<details><summary>Answer and rationale</summary>

**B.** Cache hits depend on a stable prefix. A variable moved early in the prompt invalidates every subsequent hit.

</details>

---

Facts last verified against the official sources on 2026-12-17. [Study guide](README.md) · [Notes](notes.md) · [Cheat sheet](cheat-sheet.md) · [Repository index](../README.md)
