# Claude Certified Developer – Professional

The Claude Certified Developer – Professional certification validates that an individual can operate Claude-powered applications, agents, and workflows in production at scale. It builds on the scope of [Developer – Foundations](../developer-foundations/README.md), which the exam guide treats as assumed knowledge, and is aimed at people accountable for the reliability, quality, cost, and safety of live Claude systems serving real users, including those who direct fleets of coding agents working under their supervision.

This page condenses the official exam guide and program pages. The [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF") (version 1.0, effective November 2026) is the authoritative reference, and the maintainer's study notes for this exam are in [notes.md](notes.md), with original practice questions in [practice-questions.md](practice-questions.md). The [cheat sheet](cheat-sheet.md) condenses this whole page to one printable page for the day before.

To sit this paper at its real length, [the exam simulator](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/exam-simulator.html?exam=developer-professional) runs all 70 items of CCDV-P against a 120-minute countdown and reports a scaled score with percent correct by domain.

<!-- resources:start -->

**Also here for this exam.**

- **Offline.** [The Developer Professional study guide as an EPUB](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/raw/main/downloads/developer-professional-study-guide.epub "The Developer Professional study guide as an EPUB") packages this page, the study notes, the cheat sheet, all 59 practice questions and all three mock exams into one file for an e-reader or a phone, with nothing to install and no network needed. [The printable companion](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/latest/download/claude-certifications-companion.pdf "The printable companion for this repository, as a PDF") does the same in print, for all five exams at once.
- **Online.** [The practice engine](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/quiz.html) shuffles the 104 questions written for this paper, so the answers cannot be remembered by position, and [study by domain](../guide/by-domain.md) turns a mock exam score report into the next thing to read.
- **In Claude Code.** Clone the repository and open Claude Code inside it for six commands that read the blueprint below directly: `/cert:prep-plan developer-professional` drafts a schedule, `/cert:diagnostic` finds the weakest domains, `/cert:drill` quizzes on one of them, `/cert:mock` sits a timed paper, `/cert:score-check` reads a real score report back against the domain weights, and `/cert:weekly-plan` turns that into the next week of study.
- **日本語で受験する場合.** [CCDV-P の日本語ページ](../ja/developer-professional.md "This exam in Japanese, built from Anthropic's Japanese exam guide") carries this blueprint in the words Anthropic prints in the Japanese edition of the guide, and that guide itself is mirrored beside this page as [exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam guide in force, as a PDF"). The exam is sat in either language.
- **In Claude, right now.** [Ask Claude to quiz you on this blueprint](https://claude.ai/new?q=I%20am%20preparing%20for%20the%20Claude%20Certified%20Developer%20-%20Professional%20exam%20%28CCDV-P%29.%20Anthropic%20publishes%20this%20blueprint%20for%20it%3A%0A%0A-%20Production%20Integration%2C%20Reliability%2C%20and%20Knowledge%20Grounding%3A%2020%25%0A-%20Advanced%20Agent%20Architecture%20and%20Orchestration%3A%2017%25%0A-%20Observability%20and%20Production%20Monitoring%3A%2012%25%0A-%20Evaluation%20Engineering%20and%20Quality%20Assurance%3A%2012%25%0A-%20Runtime%20Guardrails%20and%20Production%20Security%3A%2011%25%0A-%20Advanced%20Debugging%20and%20Incident%20Response%3A%2010%25%0A-%20Agent%20Fleet%20Operations%20for%20Software%20Delivery%3A%2010%25%0A-%20Cost%20and%20Latency%20Optimization%20at%20Scale%3A%208%25%0A%0AThe%20paper%20is%2070%20items%20in%20120%20minutes.%20Please%20quiz%20me%20one%20question%20at%20a%20time%2C%20drawing%20each%20domain%20in%20proportion%20to%20its%20weight%20above%2C%20and%20after%20each%20answer%20tell%20me%20which%20domain%20it%20came%20from%20and%20why%20the%20right%20answer%20is%20right.%20Use%20your%20own%20knowledge%20of%20Claude%20and%20the%20Anthropic%20documentation%2C%20and%20do%20not%20invent%20exam%20content%3A%20neither%20of%20us%20has%20seen%20the%20real%20paper. "Opens claude.ai with this exam's domains and weights already in the message box") opens a conversation with the domains and weights below already typed, so the questions you get are spread the way the real paper is. Nothing is sent until you press send, and you can edit the prompt first.

<!-- resources:end -->

## Exam facts

| Item | Detail |
| --- | --- |
| Exam code | CCDV-P |
| Questions | 70 items, of which 60 are scored and 10 are unscored |
| Time limit | 120 minutes |
| Delivery | Pearson, online proctored or at a test center |
| Passing score | 720 on a scaled range of 100 to 1,000 |
| Fee | 175 USD, before any [partner-tier discount](../guide/faq.md#pricing-and-discounts) |
| Validity | 12 months from the date you earn it |
| Prerequisites | None. Developer – Foundations is not required, but its scope is assumed knowledge |
| Language | English and Japanese |

Registration requires a partner company email address recognized in the Claude Partner Network. This certification counts toward Claude Partner Network tier eligibility.

**The unscored items matter for pacing, not for scoring.** Ten of the seventy are being trialled for future forms. They are not identified, they are mixed in with the rest, and they do not affect your result, but you still have to read and answer them inside the same 120 minutes.

## Audience

Experienced technical professionals who own deployed Claude systems rather than build them for the first time: senior and staff engineers, platform and reliability engineers, and technical leads who answer for a live system's uptime, output quality, spend, and blast radius.

The distinction from Foundations is operational. Foundations asks whether you can build on the platform. Professional asks whether you can keep what you built working, measurable, affordable, and safe once real traffic and untrusted input reach it.

## Skills measured

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#7a93ab", "pie2": "#d97757", "pie3": "#7d8c5c", "pie4": "#c9a227", "pie5": "#a17ba5", "pie6": "#5f9c93", "pie7": "#c8b08a", "pie8": "#cfa18c", "pieOpacity": "1"}}}%%
pie showData
    "Production Integration, Reliability, and Knowledge Grounding" : 20
    "Advanced Agent Architecture and Orchestration" : 17
    "Observability and Production Monitoring" : 12
    "Evaluation Engineering and Quality Assurance" : 12
    "Runtime Guardrails and Production Security" : 11
    "Advanced Debugging and Incident Response" : 10
    "Agent Fleet Operations for Software Delivery" : 10
    "Cost and Latency Optimization at Scale" : 8
```

Summary of what each domain tests. The full objective lists are in section 5 of the exam guide.

1. **Advanced Agent Architecture and Orchestration.** Orchestration patterns for production multi-agent designs and the ways they fail between agents: supervisor and worker hierarchies, parallel subagent dispatch, delegation and context-isolation boundaries, human-in-the-loop approval. Durable execution for agents that must survive interruption, restart, and a model version change. Deciding from cost, reliability, and quality data whether a running system should move between workflow and agentic patterns. Context policy at the limit: compaction and editing, persistent memory, cache-safe mid-conversation instruction changes, and keeping a large tool catalog out of the context window.

2. **Production Integration, Reliability, and Knowledge Grounding.** The heaviest domain. Resilience patterns for live integrations: retry and backoff, circuit breakers, graceful degradation, and fallbacks across models, regions, and platforms that tell a rate limit apart from a safety refusal and from a context-window stop. Scale and throughput: queueing and backpressure, batch pipeline design, multi-tenant quota, and identifying which of rate limits, token throughput, or batch economics actually binds. Production MCP and change management, including remote deployment and authentication, tool and schema versioning, and progressive rollout with rollback. Retrieval at scale: agentic search against RAG, chunking and embedding, hybrid search and reranking, citation and uncertainty declaration, and diagnosing retrieval failure by stage.

3. **Observability and Production Monitoring.** Instrumentation under debuggability and privacy constraints: distributed traces across agent loops and tool calls, token and cost metrics, cache diagnostics, structured log events, and content capture under zero-data-retention. Defining SLIs and SLOs for an LLM-backed service, alerting and dashboards, and detecting quality drift and behavioral regression, including drift that appears after a model update. Trace analysis at volume through sampling, aggregation, and failure-cohort analysis.

4. **Advanced Debugging and Incident Response.** Isolating the origin of a complex failure among model output, agent harness, tools, and data, across multi-turn, multi-agent, and non-deterministic cases, treating a refusal as a failure class in its own right. Running the incident: triage, mitigation, rollback, communication, and converting what happened into regression evaluations and monitoring coverage.

5. **Evaluation Engineering and Quality Assurance.** Offline evaluation systems: golden sets, regression suites, behavioral checks, CI/CD evaluation gates, retrieval precision and groundedness, and release criteria for prompt, model, and agent changes, plus keeping a suite valid against contamination, saturation, and coverage gaps. LLM-as-judge quality measured against human labels, with calibration, rubric design, position and bias effects, inter-rater reliability, and judge drift. Online measurement on live traffic through sampling, A/B tests, and metrics matched to the task type.

6. **Cost and Latency Optimization at Scale.** Fleet-level cost modeling and forecasting, model routing and cascades across the Claude family, caching strategy and cache diagnostics, batch against realtime economics, and per-tenant budget enforcement. Latency work that separates time to first token from total latency, then applies streaming, parallel tool execution, cache checkpointing, and effort-level tuning.

7. **Runtime Guardrails and Production Security.** Layered guardrails matched to an agent's risk profile: input and output filtering, PII redaction, hook-based policy enforcement, destructive-action prevention, sandboxing, approval gates, refusal handling, deterministic enforcement for irreversible actions, and tuning false positives against false negatives. The attack surface of a tool-using agent on untrusted content, including prompt injection, tool and memory poisoning, exfiltration paths, and the high-risk combination of private data, untrusted input, and external communication, with reference to the OWASP Top 10 for LLM Applications and the NIST AI Risk Management Framework. Identity and secrets at enterprise scale: agent and workload identity replacing static keys, least-privilege tool permissioning, and audit logging.

8. **Agent Fleet Operations for Software Delivery.** Parallel fan-out for large engineering tasks, including agents on isolated worktrees, task decomposition, and merge and conflict strategy, with fleet telemetry to diagnose fleet-level failure. Verification where generation outpaces review: AI code review introduced in shadow mode and calibrated against human review before it gates a merge. Unattended operation on goals, schedules, and events, with checkpointing, notification, and escalation. Organization-wide coding agent configuration: managed settings, MCP allowlists, telemetry, gateway routing, and a quality bar for sharing prompts, Skills, and MCP servers.

## Official documents

- [Exam guide](exam-guide.pdf "The official exam guide in force, as a PDF"), version 1.0, effective November 2026. Section 5 carries the full blueprint, section 7 carries Anthropic's own sample questions.
- [Certification policies](../guide/policies.md), including retakes, validity, and conduct.
- [Registration and scheduling](../guide/registration.md).

A Japanese edition of this guide is published alongside the English one.

## Preparing

The exam guide names no required course, and Anthropic does not guarantee that any resource produces a pass. It recommends combining production experience with the blueprint itself:

1. **Read the Developer – Foundations guide first.** Its scope is assumed, not retested, so anything there that is shaky will cost you twice.
2. **Self-assess against each objective in section 5.** The objectives are written as verbs applied to situations. If you cannot describe a time you did the thing, that is the gap.
3. **Bias your time toward domains 1 and 2**, which carry 37% between them, and do not neglect domain 7 at 11%, which is the one most often learned by accident rather than on purpose.
4. **Work section 7's sample questions** before anything else, to calibrate the cognitive level. They are scenario-based and ask for a judgment, not a definition.

This repository's own material for this exam is [notes.md](notes.md) and [practice-questions.md](practice-questions.md).

## Related certifications

- [Developer – Foundations](../developer-foundations/README.md), whose scope this exam assumes.
- [Architect – Professional](../architect-professional/README.md), which sits at the same level on the design and governance side rather than the operations side.
- [Architect – Foundations](../architect-foundations/README.md), which covers the same technologies from a design and tradeoff perspective.
- [Associate – Foundations](../associate-foundations/README.md), for non-developers who apply Claude to business workflows.
- [The full comparison](../guide/compared.md) of all five certifications.

<!-- revisions:start -->

**When this exam changes.** This page tracks exam guide version 1.0, effective November 2026. The revision of 7 December 2026 left this paper unchanged, so anything studied for it still applies exactly; [the archive](../archive/2026-11-edition/README.md) records what moved on the three papers that were rewritten. Superseded editions are mirrored rather than deleted, so a revision never quietly overwrites what you studied. Every figure here is reconciled against the published guide on each change by the checks in this repository, each change is listed in [the changelog](../CHANGELOG.md), and each is shipped as a release. Watching the repository for releases is how to be told when the next revision lands, before you sit the paper against notes that have aged.

<!-- revisions:end -->

---

Facts last verified against the official sources on 2026-12-17. [Repository index](../README.md)
