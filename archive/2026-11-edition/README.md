# Archive: the exams as they stood until 6 December 2026

On 7 December 2026 Anthropic revised three of the five certification exams. The
main pages in this repository describe the exams **as they are sat now**. This
folder keeps the previous edition intact, because a rewritten blueprint does not
make the old material worthless, and deleting it would strand anyone who was
part-way through preparing.

**Who this folder is for.** If you studied before 7 December 2026, start with
[the comparison](#what-actually-changed) below. It tells you, exam by exam, what
is still worth what you already know and what genuinely needs re-studying. If
you are starting now, you do not need this folder at all. Go to the
[current study guide](../../README.md).

## What is kept here

| Archived | Current replacement |
| --- | --- |
| [Associate notes, November edition](associate-foundations-notes.md) | [Current Associate notes](../../associate-foundations/notes.md) |
| [Developer notes, November edition](developer-foundations-notes.md) | [Current Developer notes](../../developer-foundations/notes.md) |
| [Architect notes, November edition](architect-professional-notes.md) | [Current Architect notes](../../architect-professional/notes.md) |

The superseded official exam guides are mirrored alongside the current ones, so
you can still read the source rather than take this page's word for anything:

- [Associate, superseded guide](../../associate-foundations/exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") · [current guide](../../associate-foundations/exam-guide.pdf "The official exam guide in force, as a PDF")
- [Developer, superseded guide](../../developer-foundations/exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") · [current guide](../../developer-foundations/exam-guide.pdf "The official exam guide in force, as a PDF")
- [Architect, superseded guide](../../architect-professional/exam-guide-2026-11.pdf "The superseded November 2026 exam guide, as a PDF") · [current guide](../../architect-professional/exam-guide.pdf "The official exam guide in force, as a PDF")

Two of the five exams were not revised. **Developer – Professional** and
**Architect – Foundations** are unchanged, so nothing about them is archived and
anything you studied for them still applies exactly.

## The short version

Three things changed on all three revised exams, and they are worth knowing
before the per-exam detail:

1. **Every revised paper is now 70 items, of which 60 are scored.** Ten items are unscored and are not marked as such while you sit the paper. You cannot tell which ten, so you answer all 70 as though they count.
2. **Pacing tightened to about 103 seconds an item.** The time limit stayed at 120 minutes while the item count rose. If you practiced to the old pace, practice again.
3. **The item format line changed.** All three revised guides now describe scenario-based multiple-choice items, where the superseded guides said multiple-choice and multiple-response. Each guide still carries the sentence that every item states how many responses to select, so read that line on the paper rather than assuming one answer.

What did **not** change on any of them: the 120-minute limit, the 720 pass mark
on the 100 to 1,000 scale, the fee, the absence of any hard prerequisite,
and the 12 months of validity.

## What actually changed

### Associate – Foundations

**Headline:** the blueprint was rewritten rather than reweighted, and one domain
was removed outright.

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 60, all scored | 70, of which 60 are scored |
| Domains | 7 | 6 |

| Old domain | Old weight | What happened to it |
| --- | :---: | --- |
| Output Evaluation and Validation | 21% | Renamed **Output Evaluation and Quality Control**, now 20%. Still the heaviest domain |
| Workflow Integration and Solution Design | 16% | Renamed **Workflow Design and Integration**, now 18%. Absorbed task execution |
| Governance, Risk, and Responsible Use | 15% | Renamed **Responsible Use, Data Protection, and Governance**, now 17%. Widened |
| Prompting and Task Execution | 14% | Renamed **Task Definition and Prompting**, now 15%. Lost its task-execution half |
| Product and Model Selection | 12% | Renamed **Capability, Model, and Context Selection**, now 15%. Context management added |
| Configuration and Knowledge Management | 12% | **Kept its name**, now 15% |
| Troubleshooting and Optimization | 10% | **Removed.** No longer a domain |

**If you studied the old material, re-study these:**

- **Context and memory management**, which is new material inside the selection domain. Restart, summarize, persist to a Project, or rely on memory, plus keeping memory accurate.
- **Configuration lifecycle and degradation.** Given a setup whose quality has drifted, attribute it to instructions, knowledge freshness, Skill versions, or accumulated memory. Nothing in the old blueprint tested this directly.
- **Delegation criteria applied per step**, including recognizing over-delegation. The old workflow domain did not push this far.
- **Code execution for exact computation**, and choosing the output form, which is now explicit in the evaluation domain.

**Still valid:** your output-evaluation work, which remains the heaviest domain
and changed in emphasis rather than substance. Your governance study also still
applies; it grew rather than moved.

**Troubleshooting is the one to be careful about.** The domain is gone, but the
subject matter did not vanish from the product. It is now distributed, mostly
into configuration degradation and output evaluation. Do not throw the material
away; re-file it.

### Developer – Foundations

**Headline:** this was the largest of the three revisions. Every single weight
moved, and one moved by nearly a factor of four.

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 53, all scored | 70, of which 60 are scored |
| Weight precision | One decimal place, per skill | Whole numbers, per domain |

| Domain | Old weight | New weight | Direction |
| --- | :---: | :---: | --- |
| Applications and Integration | 33.1% | 20% | Down hard, from a third to a fifth |
| Agents and Workflows | 14.7% | 17% | Up |
| Prompt and Context Engineering | 11.0% | 15% | Up |
| Model Selection and Optimization | 16.8% | 12% | Down |
| Eval, Testing, and Debugging | 2.6% | 10% | **Up almost 4x** |
| Tools and MCPs, renamed Tools and MCP | 10.6% | 10% | Flat |
| Claude Code | 3.1% | 8% | **Up 2.6x** |
| Security and Safety | 8.1% | 8% | Flat |

**A study plan built on the old weights is close to wrong for this paper.** That
is the blunt summary. Applications and integration was a third of the exam and
is now a fifth, while the two domains you could previously almost skip are now
18% between them.

**If you studied the old material, re-study these:**

- **Evaluation, testing, and debugging**, from 2.6% to 10%. This is the single biggest gap. Specifically: LLM-as-judge harnesses calibrated against human-labeled data, golden sets, regression tests, and naming failure modes from a trace. Reading about evals is not enough; build one.
- **Claude Code**, from 3.1% to 8%. Operation across CLI, desktop, IDE, web and mobile; the `CLAUDE.md` hierarchy and precedence; `settings.json`; permission modes; headless mode. Then the extension mechanisms, and when each of Skill, plugin, Rules file, hook, subagent and slash command is the right one. Use it daily for a week and this domain becomes free.
- **Agent runtime selection**, which is new: a self-hosted harness versus a managed, sandboxed runtime, decided on data custody and operational ownership.
- **Prompt caching in depth.** The revised objective names single, layered and rolling breakpoints and checkpoint placement, which is more specific than the old guide was.

**Still valid:** everything you know about the Messages API. It is a smaller
share of the paper but it is still the heaviest single domain, and the mechanics
did not change. Your security study is unchanged at 8%.

**One thing you have lost and should not look for.** The superseded guide
published a weight for every individual skill, to a tenth of a percent. That was
the only per-skill weighting in the program and it is gone. If you built a
revision plan around those decimals, the current guide cannot support it.

### Architect – Professional

**Headline:** no domain was added or removed, and no domain was renamed. One
weight was halved and the paper became more concentrated.

| | Until 6 December 2026 | Now |
| --- | --- | --- |
| Questions | 63, all scored | 70, of which 60 are scored |

| Domain | Old weight | New weight | Direction |
| --- | :---: | :---: | --- |
| Integration | 19% | 21% | Up, still the heaviest |
| Solution Design and Architecture | 17% | 18% | Up |
| Evaluation, Testing, and Optimization | 16% | 17% | Up |
| Governance, Safety, and Risk Management | 14% | 16% | Up |
| Claude Models, Prompting, and Context Engineering | 13% | 13% | **Unchanged** |
| Developer Productivity and Operational Enablement | 7% | 8% | Up |
| Stakeholder Communication and Lifecycle Management | 14% | 7% | **Halved** |

The seven points taken from stakeholder communication were spread across five
other domains. The top four now carry 72% of the paper between them, up from
66%, so it is a more concentrated exam than it was.

**If you studied the old material, re-study these:**

- **Deployment surface and agent runtime selection**, which is genuinely new material in the solution design domain. Four surfaces (Anthropic API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry) and three runtimes (Messages API loop, self-hosted Agent SDK or headless Claude Code, Claude Managed Agents), chosen under residency, compliance, model-availability and ownership constraints.
- **Integration**, simply because it is now 21% and the heaviest thing on the paper. Least privilege, retrieval architecture selection, and idempotency for side-effecting tools.
- **The permission modes by name**, in the productivity domain: `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, and `bypassPermissions`.

**Still valid, and more valuable than before:** your evaluation and governance
work, both of which gained weight. Models, prompting and context engineering is
the one domain whose weight did not move at all, so that study carries over
exactly.

**Do not discard your stakeholder communication material.** It is halved, not
removed, and at 7% it is still roughly four or five items on the paper. The
three objectives are narrow and learnable: unsupportable commitments in an SLA,
an architecture decision record that fails a stakeholder constraint, and an
incomplete operational handoff. It is the cheapest domain on the paper to
finish, precisely because it is small and specific.

## A note on the practice questions and mock exams

The practice bank and the mock exams in this repository were written against the
superseded blueprints. The subject matter is still valid preparation, and the
questions are not wrong. What is no longer accurate is their **balance**: they
over-represent what the old papers weighted heavily, and under-represent
evaluation on the Developer paper and integration on the Architect paper.

Where a domain was purely renamed, the question tags were updated. Where a domain
changed scope, they were deliberately left alone rather than re-tagged on a
guess, because a tag that claims coverage it does not have is worse than a tag
that is visibly from the old edition. The
[program changes](../../guide/program-changes.md) page records which were changed
and which were not, and why.

Rebalancing the bank against the revised blueprints is tracked as outstanding
work rather than quietly claimed as done.

## Why this folder exists

Keeping a superseded edition costs almost nothing and removes a real problem:
someone who studied in November should be able to find out precisely what their
preparation is still worth, from the same repository, without reconstructing it
from a changelog. Everything above is checkable against the two mirrored guides
linked at the top.

If you spot something here that no longer matches the official guides, that is a
bug worth reporting in [the repository's discussions](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/discussions).
