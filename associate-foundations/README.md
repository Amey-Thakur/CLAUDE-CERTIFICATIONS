# Claude Certified Associate – Foundations

The Claude Certified Associate – Foundations certification validates that an individual can apply Claude to complete business and productivity tasks with minimal guidance. It covers using built-in platform features to streamline workflows, identifying opportunities to improve processes, selecting approaches that balance quality, efficiency, and cost, and recognizing when to escalate technical work to a Claude Developer or Architect.

This page condenses the official exam guide and program pages. The [exam guide](exam-guide.pdf "The official exam guide in force, as a PDF") (version 1.1, effective 7 December 2026) is the authoritative reference, and the maintainer's study notes for this exam are in [notes.md](notes.md), with original practice questions in [practice-questions.md](practice-questions.md) and a timed [mock exam](mock-exam-1.md). The [cheat sheet](cheat-sheet.md) condenses this whole page to one printable page for the day before.

To sit this paper at its real length, [the exam simulator](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/exam-simulator.html?exam=associate-foundations) runs all 70 items of CCAO-F against a 120-minute countdown and reports a scaled score with percent correct by domain.

<!-- resources:start -->

**Also here for this exam.**

- **Offline.** [The Associate Foundations study guide as an EPUB](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/raw/main/downloads/associate-foundations-study-guide.epub "The Associate Foundations study guide as an EPUB") packages this page, the study notes, the cheat sheet, all 55 practice questions and all three mock exams into one file for an e-reader or a phone, with nothing to install and no network needed. [The printable companion](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/latest/download/claude-certifications-companion.pdf "The printable companion for this repository, as a PDF") does the same in print, for all five exams at once.
- **Online.** [The practice engine](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/guide/quiz.html) shuffles the 100 questions written for this paper, so the answers cannot be remembered by position, and [study by domain](../guide/by-domain.md) turns a mock exam score report into the next thing to read.
- **In Claude Code.** Clone the repository and open Claude Code inside it for six commands that read the blueprint below directly: `/cert:prep-plan associate-foundations` drafts a schedule, `/cert:diagnostic` finds the weakest domains, `/cert:drill` quizzes on one of them, `/cert:mock` sits a timed paper, `/cert:score-check` reads a real score report back against the domain weights, and `/cert:weekly-plan` turns that into the next week of study.
- **日本語で受験する場合.** [CCAO-F の日本語ページ](../ja/associate-foundations.md "This exam in Japanese, built from Anthropic's Japanese exam guide") carries this blueprint in the words Anthropic prints in the Japanese edition of the guide, and that guide itself is mirrored beside this page as [exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam guide in force, as a PDF"). The exam is sat in either language.
- **In Claude, right now.** [Ask Claude to quiz you on this blueprint](https://claude.ai/new?q=I%20am%20preparing%20for%20the%20Claude%20Certified%20Associate%20-%20Foundations%20exam%20%28CCAO-F%29.%20Anthropic%20publishes%20this%20blueprint%20for%20it%3A%0A%0A-%20Output%20Evaluation%20and%20Quality%20Control%3A%2020%25%0A-%20Workflow%20Design%20and%20Integration%3A%2018%25%0A-%20Responsible%20Use%2C%20Data%20Protection%2C%20and%20Governance%3A%2017%25%0A-%20Task%20Definition%20and%20Prompting%3A%2015%25%0A-%20Capability%2C%20Model%2C%20and%20Context%20Selection%3A%2015%25%0A-%20Configuration%20and%20Knowledge%20Management%3A%2015%25%0A%0AThe%20paper%20is%2070%20items%20in%20120%20minutes.%20Please%20quiz%20me%20one%20question%20at%20a%20time%2C%20drawing%20each%20domain%20in%20proportion%20to%20its%20weight%20above%2C%20and%20after%20each%20answer%20tell%20me%20which%20domain%20it%20came%20from%20and%20why%20the%20right%20answer%20is%20right.%20Use%20your%20own%20knowledge%20of%20Claude%20and%20the%20Anthropic%20documentation%2C%20and%20do%20not%20invent%20exam%20content%3A%20neither%20of%20us%20has%20seen%20the%20real%20paper. "Opens claude.ai with this exam's domains and weights already in the message box") opens a conversation with the domains and weights below already typed, so the questions you get are spread the way the real paper is. Nothing is sent until you press send, and you can edit the prompt first.

<!-- resources:end -->

## Exam facts

| Item | Detail |
| --- | --- |
| Exam code | CCAO-F |
| Questions | 70 scenario-based multiple-choice items, of which 60 are scored and 10 are unscored |
| Time limit | 120 minutes, with about 135 minutes of total seat time |
| Delivery | Pearson VUE, online proctored or at a test center |
| Passing score | 720 on a scaled range of 100 to 1,000 |
| Fee | 99 USD, before any [partner-tier discount](../guide/faq.md#pricing-and-discounts) |
| Validity | 12 months from the date you earn it |
| Prerequisites | None. No course is required |
| Language | English and Japanese |

Registration requires a partner company email address recognized in the Claude Partner Network. This certification does not count toward Claude Partner Network tier eligibility; the Developer and Architect exams do.

## Audience

The certification is intended for professionals who use Claude as a productivity tool in roles such as operations, marketing, project management, education, communications, and consulting. Candidates sit between casual prompt users and technical practitioners: they translate business objectives into effective Claude interactions, evaluate generated content critically, and know when human review or escalation is required.

It is not intended for software developers building against APIs or designing agentic systems. That scope belongs to the [Developer](../developer-foundations/README.md) and [Architect](../architect-foundations/README.md) certifications.

## Recommended experience

The exam guide recommends, but does not require:

- Regular, hands-on experience using Claude in a professional setting
- A foundational understanding of structured problem solving, workflow design, and digital tools
- Experience in a role such as business analyst, project manager, operations lead, or consultant
- A practical understanding of AI limitations, including hallucinations, context constraints, and data sensitivity

## Skills measured

| # | Domain | Weight |
| :---: | --- | :---: |
| 1 | Task Definition and Prompting | 15% |
| 2 | Output Evaluation and Quality Control | 20% |
| 3 | Capability, Model, and Context Selection | 15% |
| 4 | Workflow Design and Integration | 18% |
| 5 | Configuration and Knowledge Management | 15% |
| 6 | Responsible Use, Data Protection, and Governance | 17% |

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#d97757", "pie2": "#c9a227", "pie3": "#7d8c5c", "pie4": "#7a93ab", "pie5": "#a17ba5", "pie6": "#5f9c93", "pie7": "#c8b08a", "pie8": "#cfa18c", "pieOpacity": "1"}}}%%
pie showData
    "Output Evaluation and Quality Control" : 20
    "Workflow Design and Integration" : 18
    "Responsible Use, Data Protection, and Governance" : 17
    "Task Definition and Prompting" : 15
    "Capability, Model, and Context Selection" : 15
    "Configuration and Knowledge Management" : 15
```

Summary of what each domain tests. The full objective lists are in section 6 of the exam guide.

1. **Task Definition and Prompting.** Applying prompt structure to a business objective, its audience, constraints and source material, including the context Claude does not have by default; and decomposing deliverables too large or multifaceted for a single request.
2. **Output Evaluation and Quality Control.** Evaluating an output against its requirements, source material or professional standards, and classifying it as ready to use, needing revision, or needing human correction. Detecting unsupported content, including fabricated citations and confident invention. This is the heaviest domain.
3. **Capability, Model, and Context Selection.** Matching a task to the available capabilities, including chat, Projects, Artifacts, research, code-executed analysis, Skills, connectors and memory; and weighing model tiers and effort levels against quality, speed and cost.
4. **Workflow Design and Integration.** Carrying a research, analysis or planning deliverable end to end, from requirements through cited research and code-executed analysis to an actionable plan; and judging an existing workflow against delegation criteria such as reversibility and stakes.
5. **Configuration and Knowledge Management.** Configuring a Project for a recurring use case, choosing among instruction, knowledge source and Skill for each requirement, keeping unrelated work streams isolated, and managing the connectors a workflow needs.
6. **Responsible Use, Data Protection, and Governance.** Applying data sensitivity and privacy to what is sent, recognizing where human judgment is required, and working within organizational AI policy.

## What changed on 7 December 2026

![Animated chart of the Associate Foundations blueprint before and after 7 December 2026. The seven domains of the November blueprint leave the frame and the six current domains arrive in their place, rather than each bar moving to a new value, because the guides state no mapping between the two editions. Troubleshooting and Optimization, 10 percent, is marked as removed on the way out. Configuration and Knowledge Management is the one name that survived, now 15 percent.](../.github/assets/gif-revision-associate-foundations.gif "The seven November domains of Associate Foundations giving way to the six current ones")

Everything above describes the exam **as it is sat now**. This section records what it replaced, for anyone who studied from the previous blueprint or sat the paper before that date. The superseded guide is mirrored here as [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF"), version 1.1, effective November 2026. My notes for that edition are kept verbatim in [the November archive](../archive/2026-11-edition/associate-foundations-notes.md), with a [detailed comparison](../archive/2026-11-edition/README.md#what-actually-changed) of the two blueprints.

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 60, all scored | **70, of which 60 are scored and 10 unscored** |
| Item format | Multiple-choice and multiple-response | **Scenario-based multiple-choice** |
| Domains | 7 | **6** |

Unchanged through the revision: 120 minutes, 720 on the 100 to 1,000 range, the $99 fee, no prerequisites, 12 months of validity.

The blueprint was rewritten rather than reweighted. Five of the six domains were renamed, Configuration and Knowledge Management kept its name, and Troubleshooting and Optimization was removed.

| # | Domain, until 6 December 2026 | Weight |
| :---: | --- | :---: |
| 1 | Prompting and Task Execution | 14% |
| 2 | Output Evaluation and Validation | 21% |
| 3 | Product and Model Selection | 12% |
| 4 | Workflow Integration and Solution Design | 16% |
| 5 | Configuration and Knowledge Management | 12% |
| 6 | Governance, Risk, and Responsible Use | 15% |
| 7 | Troubleshooting and Optimization | 10% |

Output evaluation remained the heaviest domain, and prompting rose from 14% to 15% while losing its "Task Execution" half to the new workflow domain. The paper also flattened: the old spread ran 10% to 21%, the current one 15% to 20%, so there is less room to skip a domain.

Two things changed for anyone mid-preparation. Pacing went from about two minutes an item to about 103 seconds, because the paper is 70 items rather than 60. And the paper is multiple-choice only now, so guidance about items that ask for more than one response no longer applies here.

The practice questions and mock exams in this repository were written against the superseded seven-domain blueprint. They remain valid preparation for the subject matter, and their domain tags do not match the current guide. See [program changes](../guide/program-changes.md#december-7-three-exams-are-rewritten) for the full comparison.

## Official documents

| Document | Local copy | Source |
| --- | --- | --- |
| Exam guide | [PDF](exam-guide.pdf "The official exam guide in force, as a PDF") | [Partner Academy certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications) |
| Exam policy | [PDF](../guide/anthropic-certification-exam-policy.pdf "Anthropic's certification exam policy, as a PDF") | Same page |
| Terms and conditions | [PDF](../guide/certification-terms-and-conditions.pdf "Anthropic's certification terms and conditions, as a PDF") | Same page |

Registration: [Claude Certified Associate – Foundations Certification](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification). Prep courses: [Associate – Foundations prep path](https://anthropic-partners.skilljar.com/path/claude-certified-associate-foundations) (8 courses). The registration process itself is described in [Registration and scheduling](../guide/registration.md).

## Preparing

Everything above restates official material. The advice below is this repository's recommendation.

Suggested order of work:

1. Read the exam guide in full, then self-assess against each objective in section 6. The guide states it is the authoritative scope; anything not in the blueprint is not on the exam.
2. Complete the [Associate prep courses](https://anthropic-partners.skilljar.com/path/claude-certified-associate-foundations) on Partner Academy.
3. Build something real: configure a Project with instructions and knowledge sources, run a workflow through it, and review the outputs for accuracy and bias. The exam rewards applied judgment over recall.
4. Review the Anthropic documentation for Projects, Artifacts, Memory, and Skills.
5. Work the three sample questions in section 8 of the exam guide and read the rationale for each answer, including why the wrong options are wrong.

Points that commonly surprise candidates, all drawn from the official documents:

- Output Evaluation and Validation is the largest domain at 21%. Prompting is only 14%.
- Sample rationales reward verifying claims against authoritative sources rather than trusting model confidence, matching the model tier to the task rather than defaulting to the largest model, and anonymizing regulated data before upload rather than relying on instructions to the model.
- The exam is closed book. Notes, documentation, and browser translation tools are not permitted.
- There is no practice exam. The sample questions in the guide are the only official items available.

## Related certifications

- [Claude Certified Developer – Foundations](../developer-foundations/README.md), for engineers who build with the API, Claude Code, and MCP
- [Claude Certified Developer – Professional](../developer-professional/README.md), for engineers who run Claude systems in production
- [Claude Certified Architect – Foundations](../architect-foundations/README.md), for practitioners who design solutions and weigh implementation tradeoffs
- [Claude Certified Architect – Professional](../architect-professional/README.md), for architects who govern production systems at enterprise scale

<!-- revisions:start -->

**When this exam changes.** This page tracks exam guide version 1.1, effective 7 December 2026. The edition it replaced is mirrored at [exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") and the notes written against it are kept in [the archive](../archive/2026-11-edition/README.md), so a revision never quietly overwrites what you studied. Every figure here is reconciled against the published guide on each change by the checks in this repository, each change is listed in [the changelog](../CHANGELOG.md), and each is shipped as a release. Watching the repository for releases is how to be told when the next revision lands, before you sit the paper against notes that have aged.

<!-- revisions:end -->

---

Facts last verified against the official sources on 2026-12-17. [Repository index](../README.md)
