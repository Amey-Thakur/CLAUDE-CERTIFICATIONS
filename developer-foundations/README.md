# Claude Certified Developer – Foundations

The Claude Certified Developer – Foundations certification validates that an individual can build, integrate, and ship production-grade applications, agents, and workflows on the Claude platform. It covers the Claude API and client SDKs, the Claude Agent SDK, Claude Code, prompt and context engineering, evaluation and debugging, model selection and cost management, security, and tool and MCP development.

This page condenses the official exam guide and program pages. The [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF") (version 1.1, effective 7 December 2026) is the authoritative reference, and the maintainer's study notes for this exam are in [notes.md](notes.md), with original practice questions in [practice-questions.md](practice-questions.md) and a timed [mock exam](mock-exam-1.md). The [cheat sheet](cheat-sheet.md) condenses this whole page to one printable page for the day before.

To sit this paper at its real length, [the exam simulator](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/exam-simulator.html?exam=developer-foundations) runs all 53 items of CCDV-F against a 120-minute countdown and reports a scaled score with percent correct by domain.

<!-- resources:start -->

**Also here for this exam.**

- **Offline.** [The Developer Foundations study guide as an EPUB](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/raw/main/downloads/developer-foundations-study-guide.epub "The Developer Foundations study guide as an EPUB") packages this page, the study notes, the cheat sheet, all 63 practice questions and all three mock exams into one file for an e-reader or a phone, with nothing to install and no network needed. [The printable companion](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/latest/download/claude-certifications-companion.pdf "The printable companion for this repository, as a PDF") does the same in print, for all five exams at once.
- **Online.** [The practice engine](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/quiz.html) shuffles the 108 questions written for this paper, so the answers cannot be remembered by position, and [study by domain](../guide/by-domain.md) turns a mock exam score report into the next thing to read.
- **In Claude Code.** Clone the repository and open Claude Code inside it for six commands that read the blueprint below directly: `/cert:prep-plan developer-foundations` drafts a schedule, `/cert:diagnostic` finds the weakest domains, `/cert:drill` quizzes on one of them, `/cert:mock` sits a timed paper, `/cert:score-check` reads a real score report back against the domain weights, and `/cert:weekly-plan` turns that into the next week of study.
- **日本語で受験する場合.** [CCDV-F の日本語ページ](../ja/developer-foundations.md "This exam in Japanese, built from Anthropic's Japanese exam guide") carries this blueprint in the words Anthropic prints in the Japanese edition of the guide, and that guide itself is mirrored beside this page as [exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam guide in force, as a PDF"). The exam is sat in either language.
- **In Claude, right now.** [Ask Claude to quiz you on this blueprint](https://claude.ai/new?q=I%20am%20preparing%20for%20the%20Claude%20Certified%20Developer%20-%20Foundations%20exam%20%28CCDV-F%29.%20Anthropic%20publishes%20this%20blueprint%20for%20it%3A%0A%0A-%20Applications%20and%20Integration%3A%2020%25%0A-%20Agents%20and%20Workflows%3A%2017%25%0A-%20Prompt%20and%20Context%20Engineering%3A%2015%25%0A-%20Model%20Selection%20and%20Optimization%3A%2012%25%0A-%20Eval%2C%20Testing%2C%20and%20Debugging%3A%2010%25%0A-%20Tools%20and%20MCP%3A%2010%25%0A-%20Claude%20Code%3A%208%25%0A-%20Security%20and%20Safety%3A%208%25%0A%0AThe%20paper%20is%2070%20items%20in%20120%20minutes.%20Please%20quiz%20me%20one%20question%20at%20a%20time%2C%20drawing%20each%20domain%20in%20proportion%20to%20its%20weight%20above%2C%20and%20after%20each%20answer%20tell%20me%20which%20domain%20it%20came%20from%20and%20why%20the%20right%20answer%20is%20right.%20Use%20your%20own%20knowledge%20of%20Claude%20and%20the%20Anthropic%20documentation%2C%20and%20do%20not%20invent%20exam%20content%3A%20neither%20of%20us%20has%20seen%20the%20real%20paper. "Opens claude.ai with this exam's domains and weights already in the message box") opens a conversation with the domains and weights below already typed, so the questions you get are spread the way the real paper is. Nothing is sent until you press send, and you can edit the prompt first.

<!-- resources:end -->

## Exam facts

| Item | Detail |
| --- | --- |
| Exam code | CCDV-F |
| Questions | 70 scenario-based multiple-choice items, of which 60 are scored and 10 are unscored |
| Time limit | 120 minutes, with about 135 minutes of total seat time |
| Delivery | Pearson VUE, online proctored or at a test center |
| Passing score | 720 on a scaled range of 100 to 1,000 |
| Fee | 125 USD, before any [partner-tier discount](../guide/faq.md#pricing-and-discounts) |
| Validity | 12 months from the date you earn it |
| Prerequisites | None. No course is required |
| Language | English and Japanese |

Registration requires a partner company email address recognized in the Claude Partner Network. This certification counts toward Claude Partner Network tier eligibility.

## Audience

The certification is intended for technical professionals who build and ship LLM-based systems: AI and machine learning engineers, technical leads, and senior software engineers working between business requirements and implementation. It is not intended for non-technical users, for people without hands-on software development experience, or for roles limited to prompt writing alone.

## Recommended experience

The exam guide recommends, but does not require:

- One to five years of software engineering experience
- At least six months of hands-on experience with Claude or comparable LLM-based systems
- Proficiency in Python and/or TypeScript
- Fluency with REST APIs and CLI tools
- A working understanding of LLM fundamentals, agents, context management, and MCP

## Skills measured

| # | Domain | Weight |
| :---: | --- | :---: |
| 1 | Agents and Workflows | 17% |
| 2 | Applications and Integration | 20% |
| 3 | Claude Code | 8% |
| 4 | Eval, Testing, and Debugging | 10% |
| 5 | Model Selection and Optimization | 12% |
| 6 | Prompt and Context Engineering | 15% |
| 7 | Security and Safety | 8% |
| 8 | Tools and MCP | 10% |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#d97757", "pie2": "#c9a227", "pie3": "#7d8c5c", "pie4": "#7a93ab", "pie5": "#a17ba5", "pie6": "#5f9c93", "pie7": "#c8b08a", "pie8": "#cfa18c", "pieOpacity": "1"}}}%%
pie showData
    "Applications and Integration" : 20
    "Agents and Workflows" : 17
    "Prompt and Context Engineering" : 15
    "Model Selection and Optimization" : 12
    "Eval, Testing, and Debugging" : 10
    "Tools and MCP" : 10
    "Claude Code" : 8
    "Security and Safety" : 8
```

Summary of what each domain tests, with the sub-skills the guide names. The full objective lists are in section 6 of the exam guide.

**Domain 1: Agents and Workflows (17%)**

- Architecture and runtime selection: whether a workflow or an agentic architecture fits the requirements, error tolerance and audit constraints; orchestrator and subagent decomposition; a self-hosted harness against a managed, sandboxed runtime
- Agent SDK construction and hooks: building the loop and enforcing behavior deterministically

**Domain 2: Applications and Integration (20%)**

- Messages API mechanics: message structure, tool use, streaming, vision, thinking, prompt caching, structured output, stop reasons, and realtime against batch
- Application boundary and surface behavior: how Claude reads instructions on different surfaces, and what each surface does and does not carry

**Domain 3: Claude Code (8%)**

- Operation across the CLI, desktop, IDE, web and mobile: session management, the CLAUDE.md hierarchy and precedence, settings.json, permission modes, headless and streaming modes, built-in commands
- Customization and extension

**Domain 4: Eval, Testing, and Debugging (10%)**

- Constructing an evaluation for a stated quality goal: LLM-as-judge harnesses calibrated against human-labeled data, golden sets, regression tests, behavioral checks, and defensible metrics
- Failure-mode diagnosis from a trace: hallucination, refusal, under-acting, context loss, format drift, inconsistency, and where each originates

**Domain 5: Model Selection and Optimization (12%)**

- Generation mechanics and model options: tokens, context windows, sampling and non-determinism, adaptive thinking and effort levels
- Model tier selection and release planning against quality, latency and cost, including behavior change across releases

**Domain 6: Prompt and Context Engineering (15%)**

- Context management for long-running sessions: compaction, tool-output pruning, subagent isolation, and when to start fresh
- Prompt revision against a gap a regression evaluation exposed: instruction clarity, system against user placement, zero-, single- or multi-shot examples, output constraints, input sanitization
- Structured output and defensive parsing

**Domain 7: Security and Safety (8%)**

- Prompt injection and jailbreak defense for an agent processing untrusted content, with layered mitigations that do not break its function
- Deterministic guardrails and least privilege, so destructive actions cannot execute under adversarial instruction
- API key and credential handling: server-side proxying rather than client embedding, workspace-scoped against admin keys, environment separation, rotation, monitoring

**Domain 8: Tools and MCP (10%)**

- Tool design and response shaping: schema, a description that drives correct invocation, minimal actionable results, error handling, execution side, approval patterns
- MCP server development and integration: resources, tools and prompts, transport (stdio or HTTP), authentication
- Capability mechanism selection among built-in tools, custom tools, Skills and MCP servers, by where the capability lives, who maintains it, and how Claude discovers it

## What changed on 7 December 2026

Everything above describes the exam **as it is sat now**. This section records what it replaced, for anyone who studied from the previous blueprint or sat the paper before that date. The superseded guide is mirrored here as [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF"), version 1.1, effective November 2026. My notes for that edition are kept verbatim in [the November archive](../archive/2026-11-edition/developer-foundations-notes.md), with a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints.

This was the largest of the three December revisions.

![Animated chart of the Developer Foundations blueprint before and after 7 December 2026, each domain's weight moving from its November value to its current one. The domains that moved at least three points: Applications and Integration 33.1 to 20 percent, Claude Code 3.1 to 8 percent, Eval, Testing, and Debugging 2.6 to 10 percent, Model Selection and Optimization 16.8 to 12 percent, Prompt and Context Engineering 11 to 15 percent. The largest mover is Eval, Testing, and Debugging.](../.github/assets/gif-revision-developer-foundations.gif "Each Developer Foundations domain weight moving from its November value to its current one")

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 53, all scored | **70, of which 60 are scored and 10 unscored** |
| Item format | Multiple-choice and multiple-response | **Scenario-based multiple-choice** |
| Weight precision | One decimal place, per skill | **Whole numbers, per domain** |

Unchanged through the revision: 120 minutes, 720 on the 100 to 1,000 range, the $125 fee, no prerequisites, 12 months of validity. The eight domains kept their identities; one was renamed from Tools and MCPs to **Tools and MCP**.

Every weight moved, and one moved by a factor of almost four.

| Domain | Until 6 December 2026 | Now |
| --- | :---: | :---: |
| Applications and Integration | 33.1% | **20%** |
| Agents and Workflows | 14.7% | **17%** |
| Prompt and Context Engineering | 11.0% | **15%** |
| Model Selection and Optimization | 16.8% | **12%** |
| Eval, Testing, and Debugging | 2.6% | **10%** |
| Tools and MCPs, renamed Tools and MCP | 10.6% | **10%** |
| Claude Code | 3.1% | **8%** |
| Security and Safety | 8.1% | **8%** |

A study plan built on the old weights is close to wrong for this paper. Applications and integration stopped being a third of the exam and became a fifth. Evaluation, testing and debugging went from 2.6%, which was one or two items, to 10%, which is six or seven. Claude Code nearly tripled. The two domains it was once rational to skim are the two you cannot.

This exam also lost the only per-skill weighting in the program. The superseded guide published a weight for every individual skill to a tenth of a percent, which is why this page could once say that two skills alone were worth more than a whole domain. The current guide publishes whole numbers at domain level only, like the other four.

Pacing changed too: 70 items in 120 minutes is about 103 seconds each, rather than the comfortable 136 seconds that 53 items allowed. And the paper is multiple-choice only now, so guidance about items that ask for more than one response no longer applies here.

The practice questions and mock exams in this repository were written against the superseded blueprint. They remain valid preparation for the subject matter, but their balance reflects the old weights: evaluation and Claude Code are under-represented relative to this paper. See [program changes](../guide/program-changes.md#december-7-three-exams-are-rewritten) for the full comparison.

## Official documents

| Document | Local copy | Source |
| --- | --- | --- |
| Exam guide | [PDF](exam-guide.pdf "The official exam guide in force, as a PDF") | [Partner Academy certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications) |
| Exam policy | [PDF](../guide/anthropic-certification-exam-policy.pdf "Anthropic's certification exam policy, as a PDF") | Same page |
| Terms and conditions | [PDF](../guide/certification-terms-and-conditions.pdf "Anthropic's certification terms and conditions, as a PDF") | Same page |

Registration: [Claude Certified Developer – Foundations Certification](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification). Prep courses: [Developer – Foundations prep path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations) (5 courses). The registration process itself is described in [Registration and scheduling](../guide/registration.md).

## Preparing

Everything above restates official material. The advice below is this repository's recommendation.

Suggested order of work:

1. Read the exam guide in full and self-assess against every skill in section 6. The published skill weights make prioritization unambiguous: Applications and Integration alone is a third of the exam, and the top four domains cover roughly three quarters of it.
2. Complete the [Developer prep path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations). The public courses [Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api), [Introduction to Model Context Protocol](https://anthropic-partners.skilljar.com/introduction-to-model-context-protocol), and [Claude Code in Action](https://anthropic-partners.skilljar.com/claude-code-in-action) map directly to the heavy domains.
3. Build and operate at least one Claude application that exercises the API, integrates a tool, applies prompt and context engineering, and includes basic security and evaluation practice. The guide itself sets this as the preparation bar.
4. Study API mechanics you may not use daily: the Message Batches API, prompt caching, streaming, tool_choice, and stop_reason handling all appear in the blueprint or sample material.
5. Work the three sample questions in section 8 and read the rationale for each, including why the wrong options are wrong.

Points worth noting before you schedule:

- The two smallest domains, Claude Code (3.1%) and Eval, Testing, and Debugging (2.6%), together are under 6% of the exam. Budget study time accordingly, not by topic familiarity. **This reverses on 7 December 2026**: they become 8% and 10%, a combined 18%, and they are then the two domains you cannot skim. If you are sitting on or after that date, read [what changes](#what-changed-on-7-december-2026) before planning your time.
- Sample rationales reward the Message Batches API for high-volume latency-tolerant work, isolation of untrusted content plus least-privilege guardrails against prompt injection, and MCP servers for reusable cross-application tools.
- The exam is closed book, in English or Japanese, with no practice exam available.

## Related certifications

- [Claude Certified Associate – Foundations](../associate-foundations/README.md), for non-developers who apply Claude to business workflows
- [Claude Certified Architect – Foundations](../architect-foundations/README.md), which tests many of the same technologies from a design and tradeoff perspective
- [Claude Certified Architect – Professional](../architect-professional/README.md), for end-to-end solution design and governance at enterprise scale
- [Claude Certified Developer – Professional](../developer-professional/README.md), the next step on this track: operating what you have built, from observability and guardrails to cost and incident response

<!-- revisions:start -->

**When this exam changes.** This page tracks exam guide version 1.1, effective 7 December 2026. The edition it replaced is mirrored at [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") and the notes written against it are kept in [the archive](../archive/2026-11-edition/README.md), so a revision never quietly overwrites what you studied. Every figure here is reconciled against the published guide on each change by the checks in this repository, each change is listed in [the changelog](../CHANGELOG.md), and each is shipped as a release. Watching the repository for releases is how to be told when the next revision lands, before you sit the paper against notes that have aged.

<!-- revisions:end -->

---

Facts last verified against the official sources on 2026-12-17. [Repository index](../README.md)
