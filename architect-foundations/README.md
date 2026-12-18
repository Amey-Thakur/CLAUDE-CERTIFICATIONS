# Claude Certified Architect – Foundations

The Claude Certified Architect – Foundations certification validates that practitioners can make informed decisions about tradeoffs when implementing real-world solutions with Claude. It tests foundational knowledge across Claude Code, the Claude Agent SDK, the Claude API, and Model Context Protocol, the core technologies used to build production-grade applications with Claude.

This exam differs from the other four: every question is framed by one of six published production scenarios, and the exam guide is by far the most detailed of the five, with full task statements, preparation exercises, and an appendix of in-scope technologies. The [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF") (version 1.1, effective November 2026) is the authoritative reference, and the maintainer's study notes for this exam are in [notes.md](notes.md), with original practice questions in [practice-questions.md](practice-questions.md) and a timed [mock exam](mock-exam-1.md). The [cheat sheet](cheat-sheet.md) condenses this whole page to one printable page for the day before.

To sit this paper at its real length, [the exam simulator](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/exam-simulator.html?exam=architect-foundations) runs all 60 items of CCAR-F against a 120-minute countdown and reports a scaled score with percent correct by domain.

<!-- resources:start -->

**Also here for this exam.**

- **Offline.** [The Architect Foundations study guide as an EPUB](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/raw/main/downloads/architect-foundations-study-guide.epub "The Architect Foundations study guide as an EPUB") packages this page, the study notes, the cheat sheet, all 50 practice questions and all three mock exams into one file for an e-reader or a phone, with nothing to install and no network needed. [The printable companion](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/latest/download/claude-certifications-companion.pdf "The printable companion for this repository, as a PDF") does the same in print, for all five exams at once.
- **Online.** [The practice engine](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/quiz.html) shuffles the 95 questions written for this paper, so the answers cannot be remembered by position, and [study by domain](../guide/by-domain.md) turns a mock exam score report into the next thing to read.
- **In Claude Code.** Clone the repository and open Claude Code inside it for six commands that read the blueprint below directly: `/cert:prep-plan architect-foundations` drafts a schedule, `/cert:diagnostic` finds the weakest domains, `/cert:drill` quizzes on one of them, `/cert:mock` sits a timed paper, `/cert:score-check` reads a real score report back against the domain weights, and `/cert:weekly-plan` turns that into the next week of study.
- **日本語で受験する場合.** [CCAR-F の日本語ページ](../ja/architect-foundations.md "This exam in Japanese, built from Anthropic's Japanese exam guide") carries this blueprint in the words Anthropic prints in the Japanese edition of the guide, and that guide itself is mirrored beside this page as [exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam guide in force, as a PDF"). The exam is sat in either language.
- **In Claude, right now.** [Ask Claude to quiz you on this blueprint](https://claude.ai/new?q=I%20am%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20exam%20%28CCAR-F%29.%20Anthropic%20publishes%20this%20blueprint%20for%20it%3A%0A%0A-%20Agentic%20Architecture%20%26%20Orchestration%3A%2027%25%0A-%20Claude%20Code%20Configuration%20%26%20Workflows%3A%2020%25%0A-%20Prompt%20Engineering%20%26%20Structured%20Output%3A%2020%25%0A-%20Tool%20Design%20%26%20MCP%20Integration%3A%2018%25%0A-%20Context%20Management%20%26%20Reliability%3A%2015%25%0A%0AThe%20paper%20is%2060%20items%20in%20120%20minutes.%20Please%20quiz%20me%20one%20question%20at%20a%20time%2C%20drawing%20each%20domain%20in%20proportion%20to%20its%20weight%20above%2C%20and%20after%20each%20answer%20tell%20me%20which%20domain%20it%20came%20from%20and%20why%20the%20right%20answer%20is%20right.%20Use%20your%20own%20knowledge%20of%20Claude%20and%20the%20Anthropic%20documentation%2C%20and%20do%20not%20invent%20exam%20content%3A%20neither%20of%20us%20has%20seen%20the%20real%20paper. "Opens claude.ai with this exam's domains and weights already in the message box") opens a conversation with the domains and weights below already typed, so the questions you get are spread the way the real paper is. Nothing is sent until you press send, and you can edit the prompt first.

<!-- resources:end -->

## Exam facts

| Item | Detail |
| --- | --- |
| Exam code | CCAR-F |
| Questions | 60 multiple-choice and multiple-response items |
| Structure | 4 scenarios drawn at random from a published bank of 6 |
| Time limit | 120 minutes, with about 135 minutes of total seat time |
| Delivery | Pearson VUE, online proctored or at a test center |
| Passing score | 720 on a scaled range of 100 to 1,000 |
| Fee | 125 USD, before any [partner-tier discount](../guide/faq.md#pricing-and-discounts). Increased from 99 USD on June 30, 2026 |
| Validity | 12 months from the date you earn it |
| Prerequisites | None. No course is required |
| Language | English and Japanese |

Registration requires a partner company email address recognized in the Claude Partner Network. This certification counts toward Claude Partner Network tier eligibility.

## Audience

The ideal candidate is a solution architect who designs and implements production applications with Claude, typically with six or more months of practical experience across the Claude API, Agent SDK, Claude Code, and MCP. The guide expects hands-on experience with multi-agent orchestration, Claude Code team configuration, MCP interface design, structured output engineering, context management, CI/CD integration, and escalation and reliability decisions.

## Skills measured

| # | Domain | Weight |
| :---: | --- | :---: |
| 1 | Agentic Architecture & Orchestration | 27% |
| 2 | Tool Design & MCP Integration | 18% |
| 3 | Claude Code Configuration & Workflows | 20% |
| 4 | Prompt Engineering & Structured Output | 20% |
| 5 | Context Management & Reliability | 15% |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#d97757", "pie2": "#c9a227", "pie3": "#7d8c5c", "pie4": "#7a93ab", "pie5": "#a17ba5", "pie6": "#5f9c93", "pie7": "#c8b08a", "pie8": "#cfa18c", "pieOpacity": "1"}}}%%
pie showData
    "Agentic Architecture & Orchestration" : 27
    "Claude Code Configuration & Workflows" : 20
    "Prompt Engineering & Structured Output" : 20
    "Tool Design & MCP Integration" : 18
    "Context Management & Reliability" : 15
```

Task statements per domain, condensed from section 6 of the guide:

**Domain 1: Agentic Architecture & Orchestration (27%)**

1.1 Design and implement agentic loops for autonomous task execution. 1.2 Orchestrate multi-agent systems with coordinator and subagent patterns. 1.3 Configure subagent invocation, context passing, and spawning. 1.4 Implement multi-step workflows with enforcement and handoff. 1.5 Apply Agent SDK hooks for tool call interception. 1.6 Design task decomposition strategies. 1.7 Manage session state, resumption, and forking.

**Domain 2: Tool Design & MCP Integration (18%)**

2.1 Design tool interfaces with clear descriptions. 2.2 Implement structured error responses for MCP tools. 2.3 Distribute tools across agents and configure tool access. 2.4 Integrate MCP servers into Claude Code and agent workflows. 2.5 Select and apply the built-in tools (Read, Write, Edit, Bash, Grep, Glob).

**Domain 3: Claude Code Configuration & Workflows (20%)**

3.1 Configure CLAUDE.md hierarchy and scoping. 3.2 Create custom slash commands and skills. 3.3 Apply path-specific rules for conditional convention loading. 3.4 Choose between plan mode and direct execution. 3.5 Apply iterative refinement techniques. 3.6 Integrate Claude Code into CI/CD pipelines.

**Domain 4: Prompt Engineering & Structured Output (20%)**

4.1 Design prompts with explicit criteria. 4.2 Apply few-shot prompting for consistency. 4.3 Enforce structured output using tool use and JSON schemas. 4.4 Implement validation, retry, and feedback loops for extraction. 4.5 Design batch processing strategies. 4.6 Design multi-instance and multi-pass review architectures.

**Domain 5: Context Management & Reliability (15%)**

5.1 Manage conversation context to preserve critical information. 5.2 Design escalation and ambiguity resolution patterns. 5.3 Implement error propagation across multi-agent systems. 5.4 Manage context in large codebase exploration. 5.5 Design human review workflows and confidence calibration. 5.6 Preserve information provenance and handle uncertainty.

## The six exam scenarios

[![The six published Architect Foundations exam scenarios and what each one tests](../.github/assets/card-architect-scenarios.png "The six published Architect Foundations scenarios")](../.github/assets/card-architect-scenarios.png "View the six scenarios at full size")

> [!TIP]
> This is the largest preparation advantage available on any of the five exams: the scenarios are published in advance, and four of these six frame every question you will see. Rehearse each one until its likely questions are predictable.

Four of these six published scenarios appear on each exam sitting, selected at random. Knowing them in advance is an unusual and significant preparation advantage.

| # | Scenario | Primary domains |
| :---: | --- | --- |
| 1 | Customer Support Resolution Agent: built on the Agent SDK, with MCP tools such as get_customer, lookup_order, process_refund, and escalate_to_human, targeting 80%+ first-contact resolution | 1, 2, 5 |
| 2 | Code Generation with Claude Code: slash commands, CLAUDE.md configuration, plan mode versus direct execution | 3, 5 |
| 3 | Multi-Agent Research System: a coordinator delegating to search, analysis, synthesis, and report subagents producing cited reports | 1, 2, 5 |
| 4 | Developer Productivity with Claude: the Agent SDK's built-in tools and MCP servers for codebase exploration and automation | 2, 3, 1 |
| 5 | Claude Code for Continuous Integration: automated code review, test generation, and pull request feedback with low false-positive prompting | 3, 4 |
| 6 | Structured Data Extraction: from unstructured documents, with JSON schema validation and downstream integration | 4, 5 |

## Technologies named in the appendix

The guide's appendix lists what may appear on the exam. Highlights worth studying deliberately:

- **Agent SDK:** agentic loops, stop_reason handling ("tool_use" versus "end_turn"), PostToolUse hooks, subagent spawning via the Task tool, allowedTools configuration
- **MCP:** servers, tools, resources, the isError flag, tool descriptions and distribution, .mcp.json, environment variable expansion
- **Claude Code:** the CLAUDE.md hierarchy (user, project, directory), .claude/rules/ with YAML frontmatter path scoping, .claude/commands/, .claude/skills/ with SKILL.md frontmatter (context: fork, allowed-tools, argument-hint), plan mode, /memory, /compact, --resume, fork_session, the Explore subagent
- **Claude Code CLI:** -p or --print for non-interactive use, --output-format json, --json-schema for structured CI output
- **API:** tool_use with JSON schemas, tool_choice options, max_tokens, system prompts
- **Message Batches API:** 50% cost savings, up to 24-hour window, custom_id correlation, no multi-turn tool calling
- **Supporting concepts:** JSON Schema design (required versus optional, enums, nullable fields, "other" plus detail patterns, strict mode), Pydantic validation-retry loops, few-shot prompting, prompt chaining, token budgets and lost-in-the-middle effects, scratchpad files, session management, and confidence scoring with calibration

## Official documents

| Document | Local copy | Source |
| --- | --- | --- |
| Exam guide | [PDF](exam-guide.pdf "The official exam guide in force, as a PDF") | [Partner Academy certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications) |
| Exam policy | [PDF](../guide/anthropic-certification-exam-policy.pdf "Anthropic's certification exam policy, as a PDF") | Same page |
| Terms and conditions | [PDF](../guide/certification-terms-and-conditions.pdf "Anthropic's certification terms and conditions, as a PDF") | Same page |

Registration: [Claude Certified Architect – Foundations Certification](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification). Prep courses: [Architect – Foundations prep courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses). The registration process itself is described in [Registration and scheduling](../guide/registration.md).

## Preparing

Everything above restates official material. The advice below is this repository's recommendation.

1. Read the exam guide in full. At 42 pages it is the longest of the five and the only one containing scenario descriptions, per-task knowledge lists, preparation exercises, and a technology appendix. Treat it as the syllabus, because it is one.
2. Study the six scenarios until you can predict what each one will ask about. Each names its primary domains, so you can rehearse the intersection: for example, scenario 1 combines agent orchestration, MCP tool design, and escalation patterns.
3. Do the guide's own preparation exercises in section 8: build an Agent SDK agent with a complete loop, configure Claude Code for a real project including .claude/rules/ and an MCP server, design MCP tools with structured errors, and build a schema-validated extraction pipeline with a validation-retry loop.
4. Work through the appendix list and confirm you can explain and use every named item. Items as specific as the isError flag, fork_session, and --json-schema are called out because they are testable.
5. Work the sample questions in section 9 with their rationales.

Points worth noting before you schedule:

- Agentic Architecture & Orchestration is the heaviest domain at 27%. Combined with Tool Design & MCP Integration, nearly half the exam is agent and tool design.
- If you attempted this exam before June 30, 2026 and did not pass, the earlier failed attempt was cleared in the Pearson migration and you can register without a waiting period.
- Anthropic describes this certification as proving an architect can build with Claude, while [Architect – Professional](../architect-professional/README.md) proves they can design and govern solutions at enterprise scale. There is no prerequisite in either direction and Foundations does not upgrade automatically.

## Related certifications

- [Claude Certified Developer – Foundations](../developer-foundations/README.md), which tests overlapping technologies from an implementation perspective
- [Claude Certified Developer – Professional](../developer-professional/README.md), which covers the same production concerns from the operator's side rather than the designer's
- [Claude Certified Architect – Professional](../architect-professional/README.md), the next step for enterprise-scale design and governance
- [Claude Certified Associate – Foundations](../associate-foundations/README.md), for non-developers who apply Claude to business workflows

<!-- revisions:start -->

**When this exam changes.** This page tracks exam guide version 1.1, effective November 2026. The revision of 7 December 2026 left this paper unchanged, so anything studied for it still applies exactly; [the archive](../archive/2026-11-edition/README.md) records what moved on the three papers that were rewritten. Superseded editions are mirrored rather than deleted, so a revision never quietly overwrites what you studied. Every figure here is reconciled against the published guide on each change by the checks in this repository, each change is listed in [the changelog](../CHANGELOG.md), and each is shipped as a release. Watching the repository for releases is how to be told when the next revision lands, before you sit the paper against notes that have aged.

<!-- revisions:end -->

---

Facts last verified against the official sources on 2026-12-17. [Repository index](../README.md)
