# Practice questions: Architect – Professional

Fifty-eight original practice questions written for this repository against the public [exam blueprint](README.md#skills-measured), in the official item style. They are unofficial practice aids, not items from the live exam, which is covered by a non-disclosure agreement. Coverage follows the domain weights. For unlimited practice, use [Practice with Claude](../guide/practice.md).

**1. Integration.** An internal agent for account managers can read CRM records, draft emails, update opportunities, and delete contacts. Account managers only ever read records and draft emails through it. Under least privilege, what is the right change?

- A. Log every update and deletion for later audit
- B. Add a confirmation dialog before updates and deletions
- C. Restrict deletions to business hours
- D. Remove the update and delete capabilities from the agent's configuration entirely

<details><summary>Answer and rationale</summary>

**D.** Least privilege removes capabilities the role does not need, eliminating the attack and error surface rather than monitoring it. Logging (A) and confirmations (B) are compensating controls around a privilege that should not exist, and scheduling (C) narrows the window without closing it.

</details>

**2. Integration.** After a nightly document refresh, your RAG assistant's answers turned confident but wrong. Model version, prompts, and latency are unchanged. Where do you look first?

- A. The retrieval and indexing layer: whether the refresh broke the index, changed chunking, or introduced mismatched embeddings
- B. The model, which may have degraded overnight
- C. The system prompt wording
- D. The temperature setting

<details><summary>Answer and rationale</summary>

**A.** The only thing that changed is the document pipeline, and confident-but-wrong is the signature of plausible-but-irrelevant retrieved context. The pinned model (B), unchanged prompt (C), and sampling (D) do not correlate with the refresh.

</details>

**3. Integration.** Your platform will expose forty internal capabilities to agents across many teams. Loading all forty tool definitions into every agent's context is bloating prompts and degrading tool selection. What is the architectural remedy?

- A. Shorter tool descriptions across the board
- B. Progressive discovery: agents load a small task-relevant toolset, with search or namespacing to pull in others when needed
- C. One mega-tool with a mode parameter selecting among forty behaviors
- D. Limit the platform to ten capabilities

<details><summary>Answer and rationale</summary>

**B.** At large tool counts, progressive discovery beats monolithic context: each agent sees what its task needs. Uniformly terser descriptions (A) trade selection quality for tokens, a mode-switch mega-tool (C) hides forty behaviors from the selection mechanism entirely, and capping the platform (D) sacrifices the requirement.

</details>

**4. Solution Design and Architecture.** A bank wants a system that answers loan officers' policy questions with citations, and separately drafts decline letters from structured decision data. A vendor proposes one autonomous multi-agent system for both. What is the sounder architecture?

- A. The proposed multi-agent system, since both tasks involve documents
- B. One agent with all tools and a routing prompt
- C. Two simple components: a retrieval-augmented answer service for policy questions, and a templated generation workflow for letters, each evaluated on its own metrics
- D. A single fine-tuned model for both

<details><summary>Answer and rationale</summary>

**C.** Two well-understood problems with different shapes deserve the two cheapest reliable structures, independently testable and governable. Shared document-ness (A) is not an architectural argument, one agent with everything (B) couples unrelated risk profiles, and fine-tuning (D) is the most expensive path to problems retrieval and templates already solve.

</details>

**5. Solution Design and Architecture.** Your architecture review board asks why you chose a deterministic workflow over an autonomous agent for claims intake. Which justification reflects the tested decision framework?

- A. Agents are a newer pattern and less proven in general
- B. Workflows always outperform agents
- C. The team lacked time to build an agent
- D. The intake path is fully known in advance, so deterministic orchestration is cheaper, auditable, and reliable; autonomy earns its complexity only where the model must choose the path

<details><summary>Answer and rationale</summary>

**D.** The framework is structural fit: known path, deterministic orchestration; open-ended path, agent. Novelty (A) and universal claims (B) are not engineering arguments, and resourcing (C) justifies a schedule, not an architecture.

</details>

**6. Evaluation, Testing, and Optimization.** Legal review quality is subjective, and your team disagrees about whether the assistant's clause summaries are good. Two reviewers rank the same ten summaries differently, there is no single reference text per clause, and counsel has little time to give. What makes the evaluation tractable?

- A. Define a rubric with the failure modes that matter, build a labeled evaluation set with counsel, and combine rubric-based model grading with periodic human review.
- B. Ship it and count the complaints that come back, which is the only measure reflecting how it is really used.
- C. Exact string match against one reference summary per clause, scored as either correct or incorrect.
- D. Grade outputs by length, on the basis that a fuller summary has covered more of the clause it describes.

<details><summary>Answer and rationale</summary>

**A.** Subjective quality becomes measurable through rubrics, labeled sets, and mixed methodology with humans anchoring the judgment. Complaint-counting (B) measures too late, exact match (C) fails every valid paraphrase, and length (D) measures nothing.

</details>

**7. Evaluation, Testing, and Optimization.** A prompt change looks better in demos. Before rolling it to all users, what is the disciplined path?

- A. Roll it out; demos are representative
- B. Run it against the regression evaluation set, then A/B it against the current prompt on real traffic with predefined metrics before full rollout
- C. Ask the team to vote
- D. Roll out to everyone with a feedback banner

<details><summary>Answer and rationale</summary>

**B.** Changes to prompts are production changes: regression evaluation catches breakage, and an A/B on defined metrics establishes improvement before exposure. Demos (A) and votes (C) are anecdotes, and full rollout with a banner (D) is the experiment without the control.

</details>

**8. Governance, Safety, and Risk Management.** A healthcare client requires that no protected health information reach the model provider, while clinicians want free-text queries about patients. Which design meets both?

- A. Trust clinicians to avoid typing identifiers
- B. A system prompt instructing the model to forget PHI
- C. A de-identification layer that strips or tokenizes PHI before the API call, re-associating results locally, with logging and periodic audits of the boundary
- D. Blocking free-text queries entirely

<details><summary>Answer and rationale</summary>

**C.** Compliance boundaries are enforced by architecture: PHI is removed before it crosses, and the control is auditable. Trust (A) is not a control, model instructions (B) act after the data already crossed, and a hard block (D) fails the stated business need that a compliant design can meet.

</details>

**9. Stakeholder Communication and Lifecycle Management.** Your Claude solution's executive sponsor asks for "99.9% accuracy or we cancel." Accuracy on the task plateaus near 92% with human review catching the rest. What is the architect's correct move?

- A. Promise 99.9% and hope model upgrades close the gap
- B. Decline to discuss numbers with non-engineers
- C. Quietly redefine accuracy so the number reads higher
- D. Reframe the target around the end-to-end process: the system plus confidence-routed human review achieves the business outcome, with measured rates, costs, and the tradeoff curve made explicit

<details><summary>Answer and rationale</summary>

**D.** Managing expectations with explicit, honest tradeoffs is scored material at this level: the deliverable is the business outcome of the whole pipeline, not a raw model metric. Overpromising (A), stonewalling (B), and metric games (C) each destroy the trust the role exists to build.

</details>

**10. Developer Productivity and Operational Enablement.** Three teams configure Claude Code independently: conventions drift, and new engineers take days to become productive. What is the enablement fix?

- A. Ship a shared baseline: version-controlled team configuration, common skills and commands, and an onboarding path, with team-specific rules layered on top
- B. Mandate that engineers memorize the conventions
- C. Prohibit Claude Code until conventions settle
- D. Let each engineer keep personal settings only

<details><summary>Answer and rationale</summary>

**A.** Team-level enablement means shared, versioned configuration with local extension, which is what makes tooling productive at organizational scale. Memorization (B) does not configure anything, prohibition (C) discards the productivity the domain exists to deliver, and personal-only settings (D) is the drift you started with.

</details>

**11. Integration.** A customer requires that no request data leave their AWS account. Which deployment satisfies the constraint?

- A. The Claude API with a signed data processing agreement
- B. Claude through Amazon Bedrock within the customer's own account and region
- C. The Claude API with request logging disabled
- D. Any deployment, provided the data is encrypted in transit

<details><summary>Answer and rationale</summary>

**B.** A residency constraint of this kind is met by running within the customer's own cloud boundary, which is what Bedrock provides. A contractual agreement (A), disabled logging (C), and transport encryption (D) all still involve the data leaving the account.

</details>

**12. Integration.** An enterprise standardized on Google Cloud and requires identity, billing, and audit to run through existing controls. What follows?

- A. Deploy on Bedrock for feature parity
- B. Use the Claude API and replicate the controls
- C. Deploy through Vertex AI so the platform's identity, billing, and audit apply
- D. Let each team choose its own path

<details><summary>Answer and rationale</summary>

**C.** Aligning with the platform the enterprise already governs is what makes existing controls apply without duplication. A different cloud (A) creates a second control plane, replication (B) is expensive and drifts, and per-team choice (D) removes governance.

</details>

**13. Integration.** A design places Claude behind an internal service that every application calls. What is the principal benefit?

- A. It reduces token cost
- B. It removes the need for evaluation
- C. It guarantees lower latency
- D. Authentication, rate limiting, logging, and model routing are enforced in one place

<details><summary>Answer and rationale</summary>

**D.** A single integration point is where cross-cutting concerns can be applied consistently and changed once. It does not reduce token cost (A) or remove the need to evaluate (B), and an extra hop generally adds latency (C).

</details>

**14. Integration.** A legacy system can only call synchronous endpoints with a two-second timeout, but the task needs long reasoning. What is the appropriate design?

- A. Accept the request, return an identifier immediately, and deliver the result asynchronously
- B. Force the model to answer within two seconds
- C. Increase the legacy timeout
- D. Use the smallest model available

<details><summary>Answer and rationale</summary>

**A.** Decoupling submission from delivery lets the constraint and the workload coexist without degrading either. Truncating the reasoning (B, D) sacrifices the task, and changing the legacy system (C) is usually the constraint rather than an option.

</details>

**15. Integration.** A solution must run on two clouds, because one region's data cannot leave it. The two platforms expose different model versions and different tool support, and the team holds a single evaluation suite written against the first of them. What is the most important consideration?

- A. Using identical prompts in both, so that the two deployments cannot diverge in the way they are driven.
- B. Establishing which behaviors must be identical and evaluating for those on each platform.
- C. Choosing the cheaper platform for both, so that the second region does not raise the cost of a request.
- D. Deploying to whichever region is nearest the users, so that latency stays comparable across the two.

<details><summary>Answer and rationale</summary>

**B.** Cross-platform equivalence is a requirement to be defined and then verified, not assumed. Identical prompts (A) do not guarantee identical behavior, and cost (C) and proximity (D) do not address consistency.

</details>

**16. Solution Design and Architecture.** A stakeholder asks for an autonomous agent to handle an end-to-end financial approval process. What should the architect establish first?

- A. Which model to use
- B. The expected token cost
- C. Which decisions carry accountability and must remain with a person
- D. Whether the agent can be built in the available time

<details><summary>Answer and rationale</summary>

**C.** Where accountability sits determines the shape of the solution and what may be automated at all. Model choice (A), cost (B), and schedule (D) are all downstream of that boundary.

</details>

**17. Solution Design and Architecture.** Two designs meet the functional requirement. One is simpler and slightly less capable. What should decide?

- A. The more capable design, since capability is the point
- B. The design the team finds more interesting
- C. The design with more components, for future flexibility
- D. Whether the extra capability is needed by a stated requirement, weighed against the cost of complexity

<details><summary>Answer and rationale</summary>

**D.** Complexity is a cost paid continuously in operation and maintenance, so it must be bought by a real requirement. Capability for its own sake (A), preference (B), and speculative flexibility (C) all pay that cost without justification.

</details>

**18. Solution Design and Architecture.** A proposed architecture depends on the model behaving correctly for a control that regulation requires. What is the correct judgment?

- A. Unacceptable: a required control must be enforced deterministically outside the model
- B. Acceptable if evaluation shows high accuracy
- C. Acceptable with a disclaimer to the regulator
- D. Acceptable if a larger model is used

<details><summary>Answer and rationale</summary>

**A.** A regulatory control needs a guarantee, and probabilistic behavior cannot supply one however high the measured accuracy. Accuracy (B), disclosure (C), and model size (D) do not convert a tendency into a guarantee.

</details>

**19. Solution Design and Architecture.** A review of a delivered solution finds a router between two models, an evaluation suite, a human approval step, a caching layer nothing reads from, and a second retrieval path that no requirement mentions. The team asks which of these indicates over-engineering. What is the clearest sign?

- A. It uses more than one model, which doubles the surface that has to be evaluated and then maintained.
- B. Components exist that no stated requirement depends on.
- C. It has an evaluation suite, which adds work to every change anybody makes to the system afterwards.
- D. It includes a human approval step, which reintroduces the delay that automation was meant to remove.

<details><summary>Answer and rationale</summary>

**B.** Unjustified components are the definition of over-engineering and are the parts that will rot. Multiple models (A), evaluation (C), and approval steps (D) are all defensible when a requirement calls for them.

</details>

**20. Evaluation, Testing, and Optimization.** A steering group is asked to approve a solution for production. The sponsor was impressed by the demonstration, engineering is comfortable with it, and the cost estimate is signed off. Asked what accuracy it reaches on real cases, nobody in the room has a figure. What must exist first?

- A. A demonstration that impressed stakeholders, which showed the system handling a real case from end to end.
- B. Agreement from the engineering team, who are closest to how the system actually behaves in practice.
- C. A defined success criterion and measured performance against representative data.
- D. A completed cost estimate, which establishes that the solution can be afforded at the volume expected.

<details><summary>Answer and rationale</summary>

**C.** Readiness is a measured claim against a stated bar, which is what distinguishes it from an impression. Demonstrations (A), consensus (B), and cost (D) do not establish whether the system works.

</details>

**21. Evaluation, Testing, and Optimization.** An evaluation set is drawn entirely from cases the system already handles well. What is the consequence?

- A. It gives a reliable measure of quality
- B. It is acceptable if it is large enough
- C. It only matters for regulated systems
- D. It overstates performance and hides the failure modes that matter

<details><summary>Answer and rationale</summary>

**D.** An unrepresentative set measures the wrong distribution, and size cannot correct a biased sample. It is not reliable (A), scale does not fix bias (B), and the problem is universal rather than sector-specific (C).

</details>

**22. Evaluation, Testing, and Optimization.** A prompt change improves the target metric but degrades an unmeasured behavior. How is this best prevented?

- A. Maintaining a regression suite that covers behaviors the system must not lose
- B. Changing one thing at a time
- C. Reviewing changes more carefully
- D. Limiting how often prompts change

<details><summary>Answer and rationale</summary>

**A.** Silent regressions are caught by explicitly testing what must not break. Single changes (B) and careful review (C) reduce risk without detecting it, and slowing change (D) does not make it safe.

</details>

**23. Evaluation, Testing, and Optimization.** A deployed solution was evaluated once, at launch. Since then the model version has changed, the prompt has been edited twice, and the mix of incoming documents has shifted toward a new product line. No incident has been reported and costs are flat. What should trigger re-evaluation?

- A. Only a reported incident, since that is the point at which a problem is known to exist at all.
- B. A change to the model, the prompt, the data distribution, or the requirement.
- C. A fixed annual schedule, which guarantees the solution is re-checked at a predictable and planned interval.
- D. A change in cost, which is the clearest available signal that something about the system has moved.

<details><summary>Answer and rationale</summary>

**B.** Any change to the things that determine behavior invalidates prior measurement. Waiting for incidents (A) detects late, a fixed schedule (C) is unrelated to actual change, and cost (D) does not affect correctness.

</details>

**24. Governance, Safety, and Risk Management.** An architect receives a request from internal audit to retain full prompts and responses for seven years. The prompts carry patient identifiers, the retention period was copied from another system's policy, and nobody has asked what questions the audit needs to answer. How should it be treated?

- A. Implement it as specified, since audit requirements take precedence over the other design concerns here.
- B. Refuse, since retaining prompts and responses for seven years creates risk out of proportion to the benefit.
- C. Establish what the audit actually requires, since prompts and responses may contain personal or confidential data.
- D. Log responses only, which keeps a record of what the system said without storing the identifiers at all.

<details><summary>Answer and rationale</summary>

**C.** Audit and data protection are both real constraints, and the design must satisfy the audit purpose without retaining more than is warranted. Blanket implementation (A) and blanket refusal (B) ignore one side, and a partial rule (D) is arbitrary without knowing the requirement.

</details>

**25. Governance, Safety, and Risk Management.** A support agent retrieves customer-supplied attachments and web pages, then acts on what it reads using tools that can issue refunds. The proposals for making this safe are scanning for known attack strings, instructing the model to ignore embedded instructions, and requiring TLS. What is the correct treatment of that retrieved content?

- A. It is safe once scanned for known attack strings, since that removes the payloads actually seen in practice.
- B. It is safe if the model is instructed to disregard any instructions that are contained within it.
- C. It is safe if it arrives over an encrypted channel, which prevents tampering while it is in transit.
- D. It is untrusted data throughout, and the model's authority must be bounded regardless of its content.

<details><summary>Answer and rationale</summary>

**D.** The durable control is that the model cannot exceed its permissions whatever the content persuades it to attempt. String scanning (A) and prompt instructions (B) are bypassable, and transport security (C) says nothing about the content.

</details>

**26. Governance, Safety, and Risk Management.** An automated workflow sets a customer's renewal price, gets it wrong, and the customer takes the matter to the ombudsman. A vendor supplied the model, a contractor wrote the prompt, and the deploying company configured the workflow and ran it unsupervised. Who is accountable for the decision?

- A. The organization that deployed the workflow.
- B. The model provider, whose model generated the price that was then quoted to the customer.
- C. The engineer who wrote the prompt, since the prompt is what produced the behavior in question.
- D. Nobody, since the output was produced automatically rather than decided on by any person.

<details><summary>Answer and rationale</summary>

**A.** Deploying an automated decision means owning its outcomes, which is why the boundaries of automation are an architectural decision. The provider (B) supplies a capability, individual authorship (C) does not transfer organizational responsibility, and automation does not remove accountability (D).

</details>

**27. Stakeholder Communication and Lifecycle Management.** An executive sponsor asks for a single number showing how good the solution is. What is the right response?

- A. Provide the headline accuracy figure
- B. Provide the measure that matches the decision they face, with its limits stated
- C. Explain that quality cannot be summarized
- D. Provide the model's benchmark score

<details><summary>Answer and rationale</summary>

**B.** A useful metric is one tied to the decision at hand and honest about what it does not cover. A bare accuracy figure (A) and a benchmark score (D) can mislead, and refusing to summarize (C) fails the sponsor.

</details>

**28. Stakeholder Communication and Lifecycle Management.** A pilot succeeded with ten users and the business wants to roll out to two thousand. What should the architect raise first?

- A. The cost of additional licenses
- B. The need for a larger model
- C. Which assumptions held at ten users and may not hold at two thousand
- D. The training schedule

<details><summary>Answer and rationale</summary>

**C.** Scale invalidates assumptions about inputs, support, and edge cases, and naming those is the architect's contribution. Licenses (A), model size (B), and training (D) are downstream of knowing what breaks.

</details>

**29. Stakeholder Communication and Lifecycle Management.** A solution is delivered with complete documentation, a six-month warranty, and training for every user. Eighteen months on, the data has shifted, nobody has re-run the evaluation, and no one is named as responsible for it. What most reduces the risk that it decays after handover?

- A. Full documentation at delivery, which records how the system works for whoever happens to inherit it.
- B. A longer warranty period, so that defects found after handover remain the builder's responsibility to fix.
- C. Training every user, so the people relying on the system understand what it can and cannot do for them.
- D. A named owner with a defined routine for evaluation, monitoring, and update.

<details><summary>Answer and rationale</summary>

**D.** Decay is prevented by ongoing ownership and a routine, not by artifacts produced once. Documentation (A) and training (C) age, and a warranty (B) covers defects rather than drift.

</details>

**30. Claude Models, Prompting, and Context Engineering.** A contact-center solution has a routing step at very high volume, a sentiment check, a long call-transcript summary, and an escalation recommendation. The team would like one decision covering all four, to keep operations simple. How should the architect choose a model?

- A. Match each task to the smallest model that meets its requirement, and evaluate the choices made.
- B. One model for everything, for the simplicity of a single configuration to run and to monitor.
- C. The largest model for everything, so that no task is ever constrained by the capability behind it.
- D. The newest model for everything, since the most recent release is the most capable one available.

<details><summary>Answer and rationale</summary>

**A.** Different tasks have different requirements, and matching each keeps cost proportionate while evidence supports the choice. Uniform choices (B, C, D) optimize for convenience rather than fit.

</details>

**31. Claude Models, Prompting, and Context Engineering.** A production retrieval design pulls twenty passages, prepends a four-thousand-token instruction block, and carries a conversation history that grows throughout the day. Answers degrade as the day goes on. The proposal is to retrieve more passages and move to a larger window. What is the correct treatment of the context window?

- A. A capacity to fill as fully as possible, since anything left unused is simply headroom going to waste.
- B. A budget to allocate deliberately between instructions, retrieved material, and working state.
- C. A limit that only matters for long documents, which are the only inputs large enough to reach it.
- D. A setting to raise whenever quality drops, since more room allows more context to be supplied at once.

<details><summary>Answer and rationale</summary>

**B.** Context is a scarce resource whose allocation determines quality, so it is designed rather than consumed. Filling it (A) invites dilution, it matters well beyond long documents (C), and enlarging it (D) does not fix an allocation problem.

</details>

**32. Claude Models, Prompting, and Context Engineering.** A solution's prompts are maintained by three teams and have diverged. What is the appropriate remedy?

- A. Appoint one team to own all prompting
- B. Freeze the prompts
- C. Version the prompts as artifacts with defined ownership, review, and evaluation on change
- D. Move all prompts into the system prompt

<details><summary>Answer and rationale</summary>

**C.** Prompts that determine production behavior deserve the same lifecycle as code. Centralizing ownership (A) may not fit the organization, freezing (B) blocks improvement, and relocation (D) does not address governance.

</details>

**33. Developer Productivity and Operational Enablement.** An organization wants consistent Claude Code practice across many repositories. What is the most durable approach?

- A. A written policy circulated by email
- B. A one-off training session
- C. Requiring approval for each use
- D. Committed project memory and shared skills in each repository, reviewed like code

<details><summary>Answer and rationale</summary>

**D.** Conventions travel when they live in the repository and are reviewed with the work. Policies (A) and training (B) fade, and per-use approval (C) creates friction without conveying practice.

</details>

**34. Developer Productivity and Operational Enablement.** A developer enablement program reports four hundred people trained, ninety-two percent license utilization, and two million tool calls last quarter. The engineering director asks whether review turnaround and defect escape rate have moved, and nobody has looked. What is the most useful measure of whether the program is working?

- A. Change in the outcomes the tooling was adopted to improve.
- B. The number of people trained, which shows how far the program has reached across the organization.
- C. License utilization, which shows that what the organization paid for is actually being used.
- D. The volume of tool calls, which shows how heavily the tooling is exercised from day to day.

<details><summary>Answer and rationale</summary>

**A.** Enablement is justified by the outcome it moves, which is what should be measured. Attendance (B), utilization (C), and activity (D) measure uptake rather than benefit.

</details>

**35. Developer Productivity and Operational Enablement.** A team reports that Claude Code helps with new code but hurts on a legacy service. What should the architect investigate?

- A. Whether the team needs more training
- B. Whether the legacy service lacks the committed context and conventions the model needs
- C. Whether a larger model would help
- D. Whether the legacy service should be rewritten

<details><summary>Answer and rationale</summary>

**B.** A difference between codebases usually reflects a difference in the context available in each. Training (A) does not supply repository context, a larger model (C) cannot infer undocumented conventions, and a rewrite (D) is a disproportionate response to a diagnosis not yet made.

</details>

**36. Integration.** A document-analysis workload takes minutes per case and arrives in unpredictable bursts. It is currently exposed as a synchronous HTTP endpoint, and callers time out during bursts. What integration pattern suits it?

- A. Raise the caller timeout and add retries
- B. Accept the work, return a job identifier, and let callers collect the result when it is ready
- C. Scale the service horizontally behind a load balancer
- D. Cache results so repeat requests are fast

<details><summary>Answer and rationale</summary>

**B.** Work measured in minutes does not belong behind a request a caller must hold open; accepting it, acknowledging it and letting the caller retrieve the outcome decouples the burst from the response. Longer timeouts (A) move the failure without removing it and tie up connections. Horizontal scaling (C) adds capacity for a shape of traffic that is still wrong for synchronous calls. Caching (D) helps only the repeats, and these cases are new.

</details>

**37. Integration.** Your internal gateway is the single point through which every team reaches the model. You must change its response contract. Six teams consume it, on their own release cycles. What belongs in the plan?

- A. Announce a cutover date and change it then
- B. Serve both contracts for a defined overlap, with the version explicit in the request, and retire the old one once consumers have moved
- C. Change it and provide a compatibility shim in each consumer
- D. Branch the gateway per consumer

<details><summary>Answer and rationale</summary>

**B.** A shared boundary with independent consumers needs versioning and an overlap, because the teams cannot all move on your date. Making the version explicit lets each migrate when it can, and the overlap ends on evidence rather than hope. A cutover (A) breaks whoever is not ready. Shims in consumers (C) push your change into six codebases you do not own. Branching per consumer (D) multiplies the thing whose value is being single.

</details>

**38. Integration.** An agent exposes tools that act on records belonging to individual users. Today it uses one service account with broad rights, and authorization is enforced in the prompt. What should the architecture do instead?

- A. Add a system prompt rule that the agent must only touch the current user's records
- B. Carry the end user's identity into every tool call and authorize each action against that identity in the system of record
- C. Give each team its own service account
- D. Log every action with the user's name

<details><summary>Answer and rationale</summary>

**B.** Authorization belongs where it can be enforced, which is the system that owns the record, evaluated against the identity of the person on whose behalf the agent is acting. Prompt rules (A) are instructions to a component that can be confused or injected. Per-team accounts (C) narrow the grant without making it per-user. Logging (D) gives you an account of actions a broad credential was permitted to take.

</details>

**39. Solution Design and Architecture.** A regulator requires that a decision be reproducible: given the same inputs, the organization must be able to show the same outcome and the reason for it. Part of the pipeline uses the model. Where does the boundary belong?

- A. The model makes the decision, and the prompt and response are logged
- B. The model produces structured findings; a deterministic rule set turns findings into the decision, and both are recorded
- C. The model makes the decision and a second model reviews it
- D. The model makes the decision at temperature zero

<details><summary>Answer and rationale</summary>

**B.** Reproducibility is a property of the step that decides, so the decision should be made by logic that is inspectable and identical every time, with the model doing the work it is good at, which is extracting and characterizing. Logging a model decision (A) records what happened without making it reproducible. A reviewer (C) adds a second non-deterministic step. Temperature zero (D) reduces variability and is not a guarantee of identical output across versions and conditions.

</details>

**40. Solution Design and Architecture.** A design is sized on average load. At launch, a quarter of the day's volume arrives in one hour and the solution hits provider rate limits. What should have been part of the design?

- A. A larger model
- B. The peak-to-average ratio, with headroom, queueing for work that can wait, and defined behavior at the limit
- C. More application servers
- D. A retry policy with exponential backoff

<details><summary>Answer and rationale</summary>

**B.** Capacity for this kind of system is a provider limit, not a server count, so the design input is the peak and what the system does when it reaches it: shed, queue, or degrade, chosen deliberately. A larger model (A) consumes more of the same limit. More servers (C) arrive at the ceiling faster. Backoff (D) is necessary and is a response to the limit, not a plan for it.

</details>

**41. Solution Design and Architecture.** The model version your solution is built on will eventually be retired. What makes that a routine event rather than an emergency?

- A. Pinning the version so behavior never changes
- B. An evaluation set the solution is held to, so a candidate version can be qualified and the switch made on evidence
- C. Abstracting the provider behind an interface
- D. Avoiding provider-specific features

<details><summary>Answer and rationale</summary>

**B.** What makes a migration safe is being able to say whether the new version meets the bar, and that requires a standing measurement of the bar. Pinning (A) is correct for stability and is what turns retirement into a deadline you cannot meet. An interface (C) and portable features (D) reduce switching cost between providers, which is a different risk from a version within one.

</details>

**42. Solution Design and Architecture.** A single deployment serves several customers whose data must not mix. What belongs in the design beyond separate database rows?

- A. A system prompt stating which customer the session belongs to
- B. Tenant identity propagated through retrieval, tool authorization and caching, so no path can serve one tenant's content to another
- C. Encryption at rest per tenant
- D. Separate log streams per tenant

<details><summary>Answer and rationale</summary>

**B.** Leaks in these systems happen on the paths people forget: a retrieval filter that defaults to everything, a tool scoped to the service rather than the tenant, a cache keyed without the tenant. Carrying identity through all of them is what makes isolation hold. A prompt (A) is not an isolation boundary. Encryption at rest (C) protects stored data from a different threat. Separate logs (D) help investigation after the fact.

</details>

**43. Evaluation, Testing, and Optimization.** A sponsor wants the solution live in six weeks. Nobody has written down what "good enough" means. What should the architect do first?

- A. Build to the requirement and measure afterwards
- B. Agree the acceptance criteria and the measurement with the business before building, including what is unacceptable
- C. Set an internal quality target and report against it
- D. Start with a pilot and let users decide

<details><summary>Answer and rationale</summary>

**B.** A criterion agreed afterwards is negotiated against whatever the system happens to do, which is how a solution ships and is then declared a failure. Agreeing it first, in terms the business recognizes and including the failures it will not tolerate, makes the build a target rather than a proposal. Measuring afterwards (A) is the problem. An internal target (C) is the architect's opinion of success. A pilot (D) gathers reactions without a bar to hold them to.

</details>

**44. Evaluation, Testing, and Optimization.** You have a candidate change you believe is better and no appetite for exposing users to it. What gives you production evidence without production risk?

- A. A longer offline evaluation
- B. Running the candidate alongside the live system on real traffic, comparing outputs, and serving only the current one
- C. Releasing to internal staff first
- D. A canary release to one percent of users

<details><summary>Answer and rationale</summary>

**B.** Running the candidate on the real distribution while nobody is served its output gives you the comparison on genuine inputs at zero user exposure, which is exactly the constraint. A longer offline run (A) stays on the cases you already chose. Internal staff (C) are not a representative sample. A canary (D) is a good next step and does expose a slice of users, which the question rules out.

</details>

**45. Evaluation, Testing, and Optimization.** The model drafts a recommendation that an analyst accepts, edits, or rejects. Component accuracy is 91%, and the business says the process has not improved. What should be measured?

- A. Accuracy on a larger sample
- B. The outcome of the combined process: how often the analyst's final answer is right and how long it took
- C. Analyst satisfaction
- D. The edit distance between the draft and the final text

<details><summary>Answer and rationale</summary>

**B.** The deliverable is the analyst's decision, not the draft, so the measurement that answers the business is end to end: quality of the final output and the time to reach it. A model can be accurate and still slow a process down, by producing drafts that are plausible enough to require careful checking. A bigger sample (A) measures the component more precisely. Satisfaction (C) and edit distance (D) are useful signals that do not state whether the process got better.

</details>

**46. Governance, Safety, and Risk Management.** A customer exercises a right to erasure. Their personal data appears in source documents, in a vector index built from them, and in cached model responses. What does compliance require of the design?

- A. Deleting the source documents
- B. A deletion path that reaches every derived copy, including the index and any caches, with a record that it completed
- C. Excluding that customer from future indexing
- D. Encrypting the index

<details><summary>Answer and rationale</summary>

**B.** Erasure applies to the data wherever it has been copied, and retrieval architectures copy aggressively: embeddings, chunks, caches, exports. A design that cannot enumerate and clear derived copies cannot honor the request, and the record is what demonstrates it did. Deleting sources (A) leaves the index answering from the data. Future exclusion (C) addresses new copies. Encryption (D) is not deletion.

</details>

**47. Governance, Safety, and Risk Management.** An agent can issue refunds. The business wants it to handle routine cases without a queue forming. What control structure fits?

- A. Human approval for every refund
- B. Thresholds: act automatically below a defined value, require approval above it, and refuse beyond a hard ceiling
- C. A daily report of refunds issued
- D. Approval for the first refund of each session

<details><summary>Answer and rationale</summary>

**B.** Tiering the control by the size of the consequence is what lets routine work flow while keeping a human on the decisions that matter, and a ceiling bounds the worst case regardless. Approving everything (A) recreates the queue. A report (C) is detection. Approving the first (D) authorizes a session rather than an amount.

</details>

**48. Governance, Safety, and Risk Management.** One of your agent's tools calls a third-party service that now processes customer data. What must the architecture account for?

- A. The service's uptime
- B. That the third party is a processor in your data path, requiring the same diligence, contractual terms and disclosure as any other, and a design that limits what reaches it
- C. The latency the call adds
- D. The cost per call

<details><summary>Answer and rationale</summary>

**B.** Adding a tool can quietly add a data processor, and the obligations that attach to customer data do not stop at your boundary. The design question is what the tool actually needs to receive, and the governance question is whether the relationship is documented and disclosed. Uptime (A), latency (C) and cost (D) are real operational concerns and none of them is the compliance exposure.

</details>

**49. Governance, Safety, and Risk Management.** An automated decision affected two thousand customers incorrectly over three weeks before anyone noticed. What does the organization need in order to respond properly?

- A. A fix and a post-mortem
- B. The ability to identify exactly who was affected and how, so those decisions can be reviewed, corrected and communicated
- C. A public statement
- D. Disabling the automation

<details><summary>Answer and rationale</summary>

**B.** Responding to a wrong automated decision means finding the decisions, and that depends on having recorded enough per decision to reconstruct and bound the population. Without it, the organization knows something went wrong and cannot say to whom. A fix and a post-mortem (A) address recurrence. A statement (C) needs the facts from B to be accurate. Disabling (D) stops the bleeding and repairs nothing already done.

</details>

**50. Claude Models, Prompting, and Context Engineering.** A pipeline has five steps of differing difficulty, and the team proposes the most capable model everywhere "to be safe". Cost is three times the budget. What is the architect's approach?

- A. Use the cheapest model that passes the demo for every step
- B. Set a quality floor per step, then choose for each step the least expensive option that clears it, measured on that step's own cases
- C. Use the most capable model and negotiate the budget
- D. Use a mid-tier model uniformly

<details><summary>Answer and rationale</summary>

**B.** Difficulty varies by step, so the economical design varies by step, and the only defensible way to choose is against a stated floor on that step's real inputs. That also produces the evidence for the budget conversation. The cheapest that demos well (A) sets the bar at an anecdote. Most capable everywhere (C) is the position the measurement exists to test. A uniform mid-tier (D) replaces one assumption with another and will be wrong on both the hardest and the easiest steps.

</details>

**51. Claude Models, Prompting, and Context Engineering.** A request assembles a long system prompt, a variable number of retrieved passages, and a growing conversation history. On long conversations the retrieved passages are the first thing crowded out. What should the design do?

- A. Reduce the system prompt
- B. Budget the window explicitly, with a floor for retrieved evidence and a bounded, summarized history
- C. Retrieve fewer passages always
- D. Start a new conversation periodically

<details><summary>Answer and rationale</summary>

**B.** When three claimants share one window, the one without a reserved share loses, and here that is the evidence the answer is supposed to be grounded in. Allocating deliberately, with history compacted rather than accumulated, keeps grounding intact as the conversation grows. Shrinking the system prompt (A) buys room once. Retrieving less (C) degrades every request to protect the long ones. Resetting (D) discards context the user expects to be remembered.

</details>

**52. Claude Models, Prompting, and Context Engineering.** A step in your solution involves genuinely hard reasoning, and the team is considering giving the model more room to think. What determines whether that belongs in the design?

- A. Whether the model supports it
- B. Whether the accuracy it buys on this step's cases justifies the added latency and cost, measured against the step's requirement
- C. Whether the step is the slowest in the pipeline
- D. Whether stakeholders expect reasoning to be shown

<details><summary>Answer and rationale</summary>

**B.** More deliberation is a trade, not an upgrade: it earns accuracy and spends time and tokens, and whether that is worth it depends on this step's bar and its latency budget. Support (A) makes it possible rather than appropriate. Being the slowest step (C) argues against adding latency without saying what is gained. Stakeholder expectation (D) is a presentation question, not a design one.

</details>

**53. Claude Models, Prompting, and Context Engineering.** Downstream services parse the model's output. The team wants to improve the prompt, and every prompt change risks altering the shape of what comes back. What should the architecture establish?

- A. A rule that prompts may only be changed at major releases
- B. The output schema as a contract, validated on every response and covered by tests, so prompt changes are free to improve wording without breaking consumers
- C. A parser tolerant of format variation
- D. Notifying consumers before each prompt change

<details><summary>Answer and rationale</summary>

**B.** Separating the contract from the prompt is what lets the prompt evolve: consumers depend on a validated schema, and a change that would break it fails before it ships rather than downstream. Restricting changes to major releases (A) slows improvement without making the shape safe. A tolerant parser (C) accepts malformed output and passes the ambiguity on. Notification (D) transfers the problem to six teams.

</details>

**54. Governance, Safety, and Risk Management.** Your design must satisfy GDPR for EU customer data. Which requirement most directly shapes the architecture?

- A. Response latency targets
- B. The choice of programming language
- C. Data minimization, purpose limitation, and the ability to delete personal data on request
- D. The number of model providers

<details><summary>Answer and rationale</summary>

**C.** GDPR drives minimization, purpose limitation, and erasure, all of which shape design.

</details>

**55. Stakeholder Communication and Lifecycle Management.** A team is writing an architecture decision record for its choice to host the agent loop itself rather than use a managed service. The drafts variously record only the final design, the people who were in the room, and the delivery timeline. What belongs in the record?

- A. The final design only, since that is what anyone reading the record later will actually need to work from.
- B. The decision, the alternatives considered, the tradeoffs, and the constraints that drove the choice.
- C. The team members involved, so that later questions about it can be directed to the right people.
- D. The implementation timeline, so that the record doubles as the plan for delivering the work it describes.

<details><summary>Answer and rationale</summary>

**B.** A decision record captures alternatives and tradeoffs, not just the outcome.

</details>

**56. Stakeholder Communication and Lifecycle Management.** A ten-user pilot is about to expand to two thousand users. What should the architect raise first?

- A. Which assumptions held at ten users and may not hold at two thousand
- B. License cost
- C. Whether a larger model is needed
- D. The training rollout plan

<details><summary>Answer and rationale</summary>

**A.** Scale invalidates assumptions about inputs, support, and edge cases, and surfacing those is the architect's contribution. Cost (B), model size (C), and training (D) follow from knowing what breaks.

</details>

**57. Developer Productivity and Operational Enablement.** A team's first week with Claude Code on a large existing service goes badly: suggestions ignore the project's own patterns, put new files in the wrong places, and reintroduce approaches the team abandoned a year ago. The repository is large, polyglot, and has many contributors. What most often blocks good results here?

- A. The size of the repository, which exceeds what can be held in view at any one time.
- B. The programming language, since some languages are far better represented than others are.
- C. The absence of committed context describing the conventions and structure.
- D. The number of contributors, whose differing styles leave no single pattern there to follow.

<details><summary>Answer and rationale</summary>

**C.** Missing project context is the usual cause, and it is the one the team can fix. Size (A), language (B), and contributor count (D) do not by themselves prevent good results.

</details>

**58. Stakeholder Communication and Lifecycle Management.** A solution is handed from the team that built it to the team that will operate it. The handover pack holds the source code, a recorded demonstration, and a list of the prompts used. A year later nobody can say whether it still performs as it did. What should be handed over so that it survives its first year?

- A. The source code, which is the complete and authoritative description of what the system actually does.
- B. The evaluation suite, the criteria, the owner, and the routine for re-checking.
- C. A recorded demonstration, which shows the operating team what correct behavior is supposed to look like.
- D. A list of the prompts used, so that the operating team can see exactly how the model is being driven.

<details><summary>Answer and rationale</summary>

**B.** Continuity depends on being able to measure and maintain, with someone responsible. Code (A), a demonstration (C), and prompts (D) are artifacts without the means to verify them.

</details>

---

These questions are the maintainer's original work for self-assessment. [Study guide](README.md) · [Study notes](notes.md) · [Mock exam](mock-exam-1.md) · [Repository index](../README.md)
