# Claude Certified Architect – Professional

The Claude Certified Architect – Professional certification validates that an individual can design, build, and deliver production-grade AI solutions on the Claude platform: selecting models, architectures, and API patterns; applying prompt and context engineering; integrating Claude into enterprise systems; and incorporating evaluation, security, compliance, and governance into designs. Anthropic summarizes the distinction from Foundations this way: Foundations proves an architect can build with Claude, Professional proves they can design and govern Claude solutions at enterprise scale.

This page condenses the official exam guide and program pages. The [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF") (version 1.1, effective 7 December 2026) is the authoritative reference, and the maintainer's study notes for this exam are in [notes.md](notes.md), with original practice questions in [practice-questions.md](practice-questions.md) and a timed [mock exam](mock-exam-1.md). The [cheat sheet](cheat-sheet.md) condenses this whole page to one printable page for the day before.

To sit this paper at its real length, [the exam simulator](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/exam-simulator.html?exam=architect-professional) runs all 63 items of CCAR-P against a 120-minute countdown and reports a scaled score with percent correct by domain.

<!-- resources:start -->

**Also here for this exam.**

- **Offline.** [The Architect Professional study guide as an EPUB](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/raw/main/downloads/architect-professional-study-guide.epub "The Architect Professional study guide as an EPUB") packages this page, the study notes, the cheat sheet, all 58 practice questions and all three mock exams into one file for an e-reader or a phone, with nothing to install and no network needed. [The printable companion](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/latest/download/claude-certifications-companion.pdf "The printable companion for this repository, as a PDF") does the same in print, for all five exams at once.
- **Online.** [The practice engine](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/quiz.html) shuffles the 103 questions written for this paper, so the answers cannot be remembered by position, and [study by domain](../guide/by-domain.md) turns a mock exam score report into the next thing to read.
- **In Claude Code.** Clone the repository and open Claude Code inside it for six commands that read the blueprint below directly: `/cert:prep-plan architect-professional` drafts a schedule, `/cert:diagnostic` finds the weakest domains, `/cert:drill` quizzes on one of them, `/cert:mock` sits a timed paper, `/cert:score-check` reads a real score report back against the domain weights, and `/cert:weekly-plan` turns that into the next week of study.
- **日本語で受験する場合.** [CCAR-P の日本語ページ](../ja/architect-professional.md "This exam in Japanese, built from Anthropic's Japanese exam guide") carries this blueprint in the words Anthropic prints in the Japanese edition of the guide, and that guide itself is mirrored beside this page as [exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam guide in force, as a PDF"). The exam is sat in either language.
- **In Claude, right now.** [Ask Claude to quiz you on this blueprint](https://claude.ai/new?q=I%20am%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Professional%20exam%20%28CCAR-P%29.%20Anthropic%20publishes%20this%20blueprint%20for%20it%3A%0A%0A-%20Integration%3A%2021%25%0A-%20Solution%20Design%20and%20Architecture%3A%2018%25%0A-%20Evaluation%2C%20Testing%2C%20and%20Optimization%3A%2017%25%0A-%20Governance%2C%20Safety%2C%20and%20Risk%20Management%3A%2016%25%0A-%20Claude%20Models%2C%20Prompting%2C%20and%20Context%20Engineering%3A%2013%25%0A-%20Developer%20Productivity%20and%20Operational%20Enablement%3A%208%25%0A-%20Stakeholder%20Communication%20and%20Lifecycle%20Management%3A%207%25%0A%0AThe%20paper%20is%2070%20items%20in%20120%20minutes.%20Please%20quiz%20me%20one%20question%20at%20a%20time%2C%20drawing%20each%20domain%20in%20proportion%20to%20its%20weight%20above%2C%20and%20after%20each%20answer%20tell%20me%20which%20domain%20it%20came%20from%20and%20why%20the%20right%20answer%20is%20right.%20Use%20your%20own%20knowledge%20of%20Claude%20and%20the%20Anthropic%20documentation%2C%20and%20do%20not%20invent%20exam%20content%3A%20neither%20of%20us%20has%20seen%20the%20real%20paper. "Opens claude.ai with this exam's domains and weights already in the message box") opens a conversation with the domains and weights below already typed, so the questions you get are spread the way the real paper is. Nothing is sent until you press send, and you can edit the prompt first.

<!-- resources:end -->

## Exam facts

| Item | Detail |
| --- | --- |
| Exam code | CCAR-P |
| Questions | 70 scenario-based multiple-choice items, of which 60 are scored and 10 are unscored |
| Time limit | 120 minutes, with about 135 minutes of total seat time |
| Delivery | Pearson VUE, online proctored or at a test center |
| Passing score | 720 on a scaled range of 100 to 1,000 |
| Fee | 175 USD, before any [partner-tier discount](../guide/faq.md#pricing-and-discounts) |
| Validity | 12 months from the date you earn it |
| Prerequisites | None. Architect – Foundations is not required and does not upgrade into Professional |
| Language | English and Japanese |

Registration requires a partner company email address recognized in the Claude Partner Network. This certification counts toward Claude Partner Network tier eligibility.

## Audience

The certification is intended for mid- to senior-level professionals who design and deliver production LLM solutions: solution architects, AI and ML engineers, technical leads, and senior software engineers. These practitioners translate business problems into scalable AI systems, lead architectural decisions, and engage stakeholders on security, legal, and executive concerns, typically across industries such as financial services, healthcare, retail, technology, education, and government.

It is not intended for entry-level developers, casual users, or roles limited to isolated tasks such as prompt writing without broader system design responsibility.

## Recommended experience

The exam guide recommends, but does not require:

- A foundation in software engineering best practices: modular design, separation of concerns, scalability
- Three or more years in systems architecture or platform engineering
- Six or more months of hands-on experience with Claude or comparable LLM systems in production
- Experience delivering end-to-end systems from discovery through deployment and operation

## Skills measured

| # | Domain | Weight |
| :---: | --- | :---: |
| 1 | Solution Design and Architecture | 18% |
| 2 | Claude Models, Prompting, and Context Engineering | 13% |
| 3 | Integration | 21% |
| 4 | Evaluation, Testing, and Optimization | 17% |
| 5 | Governance, Safety, and Risk Management | 16% |
| 6 | Stakeholder Communication and Lifecycle Management | 7% |
| 7 | Developer Productivity and Operational Enablement | 8% |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#d97757", "pie2": "#c9a227", "pie3": "#7d8c5c", "pie4": "#7a93ab", "pie5": "#a17ba5", "pie6": "#5f9c93", "pie7": "#c8b08a", "pie8": "#cfa18c", "pieOpacity": "1"}}}%%
pie showData
    "Integration" : 21
    "Solution Design and Architecture" : 18
    "Evaluation, Testing, and Optimization" : 17
    "Governance, Safety, and Risk Management" : 16
    "Claude Models, Prompting, and Context Engineering" : 13
    "Developer Productivity and Operational Enablement" : 8
    "Stakeholder Communication and Lifecycle Management" : 7
```

Summary of what each domain tests. The full objective lists are in section 6 of the exam guide.

1. **Solution Design and Architecture.** Translating business problems into Claude-based solutions; designing end-to-end architectures with feedback loops; choosing among workflow, agentic, and augmented-LLM patterns; multi-agent orchestration; aligning designs to business value and performance SLAs.
2. **Claude Models, Prompting, and Context Engineering.** Model selection tradeoffs, system prompt and guardrail design, zero-shot to chain-of-thought techniques, context window and token optimization, and prompt reuse through caching, modular prompts, and Skills.
3. **Integration.** The heaviest domain. Tool and agent configuration review for capability bloat, authentication and authorization analysis, accuracy-latency tradeoffs, observability at scale, RAG pipeline design with chunking and indexing strategy, retrieval matched to data shape, protocol selection (MCP, API and CLI, agent-to-agent), and progressive discovery versus monolithic context.
4. **Evaluation, Testing, and Optimization.** Metric definition across accuracy, latency, cost, safety, and security; evaluation datasets and mixed-methodology test frameworks; A/B testing; diagnosing prompt failure, hallucination, and model mismatch; monitoring through logging and observability tooling.
5. **Governance, Safety, and Risk Management.** Guardrails and safety controls, failure mode identification, human-in-the-loop validation, regulatory compliance including GDPR, HIPAA, and FedRAMP, and ethical considerations of bias, fairness, and transparency.
6. **Stakeholder Communication and Lifecycle Management.** Structured discovery, communicating architectural decisions and tradeoffs, managing expectations and SLAs, documenting architectures, and supporting the lifecycle from discovery to iteration.
7. **Developer Productivity and Operational Enablement.** Configuring Claude tooling for teams, improving developer workflows with AI-assisted tooling, and supporting debugging and operational issues.

## What changed on 7 December 2026

![Animated chart of the Architect Professional blueprint before and after 7 December 2026, each domain's weight moving from its November value to its current one. The domains that moved at least three points: Stakeholder Communication and Lifecycle Management 14 to 7 percent. The largest mover is Stakeholder Communication and Lifecycle Management.](../.github/assets/gif-revision-architect-professional.gif "Each Architect Professional domain weight moving from its November value to its current one")

Everything above describes the exam **as it is sat now**. This section records what it replaced, for anyone who studied from the previous blueprint or sat the paper before that date. The superseded guide is mirrored here as [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF"), version 1.1, effective November 2026. My notes for that edition are kept verbatim in [the November archive](../archive/2026-11-edition/architect-professional-notes.md), with a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints.

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 63, all scored | **70, of which 60 are scored and 10 unscored** |
| Item format | Multiple-choice and multiple-response | **Scenario-based multiple-choice** |

Unchanged through the revision: 120 minutes, 720 on the 100 to 1,000 range, the $175 fee, the absence of any hard prerequisite, 12 months of validity. The seven domains kept their identities and were renamed from `&` to `and`.

| Domain | Until 6 December 2026 | Now |
| --- | :---: | :---: |
| Integration | 19% | **21%** |
| Solution Design and Architecture | 17% | **18%** |
| Evaluation, Testing, and Optimization | 16% | **17%** |
| Governance, Safety, and Risk Management | 14% | **16%** |
| Claude Models, Prompting, and Context Engineering | 13% | 13% |
| Developer Productivity and Operational Enablement | 7% | **8%** |
| Stakeholder Communication and Lifecycle Management | 14% | **7%** |

One change dominated: stakeholder communication and lifecycle management was halved, from 14% to 7%, and is now the lightest domain on the paper. The seven points were spread across the five domains that gained: integration and governance took two each, and solution design, evaluation and developer productivity one each. The combination of governance and stakeholder communication, which this page once described as 28% of the exam, is now 23%.

The top four domains now carry 72% between them, up from 66%, so the paper is more concentrated in design, integration and evaluation than it was.

Pacing changed too: 70 items in 120 minutes rather than 63, about 103 seconds an item. And the paper is multiple-choice only now, so guidance about items that ask for more than one response no longer applies here.

The practice questions and mock exams in this repository were written against the superseded blueprint, and over-represent stakeholder communication relative to this paper. See [program changes](../guide/program-changes.md#december-7-three-exams-are-rewritten) for the full comparison.

## Official documents

| Document | Local copy | Source |
| --- | --- | --- |
| Exam guide | [PDF](exam-guide.pdf "The official exam guide in force, as a PDF") | [Partner Academy certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications) |
| Exam policy | [PDF](../guide/anthropic-certification-exam-policy.pdf "Anthropic's certification exam policy, as a PDF") | Same page |
| Terms and conditions | [PDF](../guide/certification-terms-and-conditions.pdf "Anthropic's certification terms and conditions, as a PDF") | Same page |

Registration: [Claude Certified Architect – Professional Certification](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification). Prep courses: [Architect – Professional prep path](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) (5 courses). The registration process itself is described in [Registration and scheduling](../guide/registration.md).

## Preparing

Everything above restates official material. The advice below is this repository's recommendation.

1. Read the exam guide in full and self-assess against every objective in section 6. Integration (19%), Solution Design (17%), and Evaluation (16%) together are more than half the exam.
2. Complete the [Architect – Professional prep path](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional). The guide also directs candidates to the official documentation for the Claude API, models, prompt engineering, MCP, and Skills.
3. Build and operate at least one end-to-end Claude solution that includes RAG, evaluation, and observability. The guide sets this as the preparation bar; the exam tests judgment that is difficult to acquire from reading alone.
4. Rehearse architectural decision-making: model selection, integration protocol choice, and security tradeoffs. Two domains, Governance and Stakeholder Communication, reward the ability to justify decisions, not only to make them.
5. Work the three sample questions in section 8 and read the rationale for each.

Points worth noting before you schedule:

- Sample rationales reward removing unneeded agent capabilities outright under least privilege rather than logging or confirming their use, ordering static prompt content first and enabling prompt caching to cut both latency and cost, and suspecting the retrieval and indexing layer first when a RAG system degrades after a document refresh.
- Stakeholder Communication and Lifecycle Management at 14% is unusual among technical certifications. Discovery, documentation, and expectation management are scored material.
- The exam is closed book, in English or Japanese, with no practice exam available.

## Related certifications

- [Claude Certified Architect – Foundations](../architect-foundations/README.md), the natural starting point for the architect track
- [Claude Certified Developer – Foundations](../developer-foundations/README.md), for hands-on implementation depth
- [Claude Certified Developer – Professional](../developer-professional/README.md), for the engineers who will operate what you design
- [Claude Certified Associate – Foundations](../associate-foundations/README.md), for non-developers who apply Claude to business workflows

<!-- revisions:start -->

**When this exam changes.** This page tracks exam guide version 1.1, effective 7 December 2026. The edition it replaced is mirrored at [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") and the notes written against it are kept in [the archive](../archive/2026-11-edition/README.md), so a revision never quietly overwrites what you studied. Every figure here is reconciled against the published guide on each change by the checks in this repository, each change is listed in [the changelog](../CHANGELOG.md), and each is shipped as a release. Watching the repository for releases is how to be told when the next revision lands, before you sit the paper against notes that have aged.

<!-- revisions:end -->

---

Facts last verified against the official sources on 2026-12-17. [Repository index](../README.md)
