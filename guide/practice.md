# Practice with Claude

There is no official practice exam, and the [exam NDA](policies.md#confidentiality) forbids sharing real questions. What remains, and works well, is generating your own practice from the published blueprints using Claude itself. The questions Claude produces are practice aids in the official style, not leaked items, which keeps this method both effective and clean.

The fastest way to test yourself is the [practice engine](quiz.md): a shuffled, timed, scored exam drawn from all 398 questions, in the browser or from a terminal. It reorders questions and options on every run, so nothing can be memorized by position.

To sit a paper at its real length under real conditions, use the [exam simulator](exam-simulator.md): the item count your exam actually carries, a 120-minute deadline that does not pause, and a score report with percent correct by domain.

Start with the written sets. Each certification folder contains thirty-five practice questions with answers and rationales shown inline, twenty-five for Developer – Professional, plus three timed mock exams of fifteen questions each with domains hidden, an answer key at the end, and a score-interpretation table.

| Certification | Practice questions | Mock exams |
| --- | :---: | --- |
| Associate – Foundations | [35](../associate-foundations/practice-questions.md) | [1](../associate-foundations/mock-exam-1.md) · [2](../associate-foundations/mock-exam-2.md) · [3](../associate-foundations/mock-exam-3.md) |
| Developer – Foundations | [35](../developer-foundations/practice-questions.md) | [1](../developer-foundations/mock-exam-1.md) · [2](../developer-foundations/mock-exam-2.md) · [3](../developer-foundations/mock-exam-3.md) |
| Developer – Professional | [25](../developer-professional/practice-questions.md) | [1](../developer-professional/mock-exam-1.md) · [2](../developer-professional/mock-exam-2.md) · [3](../developer-professional/mock-exam-3.md) |
| Architect – Foundations | [35](../architect-foundations/practice-questions.md) | [1](../architect-foundations/mock-exam-1.md) · [2](../architect-foundations/mock-exam-2.md) · [3](../architect-foundations/mock-exam-3.md) |
| Architect – Professional | [35](../architect-professional/practice-questions.md) | [1](../architect-professional/mock-exam-1.md) · [2](../architect-professional/mock-exam-2.md) · [3](../architect-professional/mock-exam-3.md) |

Take the practice set to learn, then the mock exams under timed conditions to measure, then the simulator at full length to rehearse.

```mermaid
flowchart LR
    A["Practice questions<br/>answers and rationales inline"] -->|learn| B["Mock exams<br/>15 items, domains hidden"]
    B -->|measure| C["Exam simulator<br/>full length, unpausable clock"]
    C -->|rehearse| D[Sit the exam]
    E["Flashcards<br/>for recall, not judgment"] -.->|alongside| A
    F["Practice engine<br/>the whole bank, shuffled"] -.->|drill a weak domain| B
```

Each arrow is doing different work, which is why skipping a stage does not save
time. The practice set teaches, because the rationale is next to the answer. The
mock exams measure, because the domains are hidden and the clock is running. The
simulator rehearses, because it is the only one at your paper's real length,
where the thing being tested is your stamina and pacing rather than your recall.

The fastest route: this repository ships the coach as a built-in [Claude skill](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/blob/main/.claude/skills/exam-coach/SKILL.md). Clone the repository, open Claude Code inside it, and say "quiz me for the Developer exam". The skill reads the blueprints and exam guides in place and runs the whole coaching loop, including domain-weighted quizzes, drills, and a timed-style mock exam with a score-report-style breakdown. The prompts below do the same anywhere else Claude runs.

Setup that makes every prompt below better: create a Claude Project, upload the [exam guide PDF](../guide/official-sources.md) for your certification as knowledge, and set the Project instructions to "You are an exam coach for the {certification name} exam. Ground everything in the attached exam guide. Never invent facts about the exam itself."

> [!IMPORTANT]
> Generated questions are study aids, never real exam items. The item bank is confidential and rotates, so treating any question set as "the real ones" is both a policy violation and a poor strategy.

For memorization rather than judgment, the [flashcard deck](flashcards.md) covers every fact, domain weight, rule, and glossary term, and imports straight into Anki, Quizlet, or RemNote.

## Slash commands in Claude Code

Cloning the repository and opening Claude Code inside it gives six commands that read the blueprints and the question bank directly:

| Command | What it does |
| --- | --- |
| `/cert:diagnostic` | A short blueprint-weighted assessment that ranks your weak domains by what they cost on the real exam |
| `/cert:drill` | Teaches and tests one domain, escalating on success and re-teaching after repeated misses |
| `/cert:mock` | A timed paper under exam conditions, scored with a per-domain breakdown |
| `/cert:prep-plan` | A study plan shaped by your hours, experience, and target date |
| `/cert:weekly-plan` | One week of dated sessions, each with material and a verifiable output |
| `/cert:score-check` | Reads a score report and decides: book it, close the gap, or rebuild |

The prompts below do the same work anywhere else Claude runs.

## Blueprint quiz generator

Paste a domain's objectives from your certification's study page, then:

```text
Using the attached exam guide, write 10 practice questions for the domain
"{domain name}". Match the official style: scenario-based multiple choice,
four options, exactly one best answer, distractors that are plausible but
fail the stated constraint. Mix in two multiple-response items that state
how many responses to select.

Ask me the questions one at a time. After each answer, tell me whether I
was right, then explain why each wrong option is wrong, the way the
official sample rationales do. Track my score by objective and show the
breakdown at the end.
```

## Weak-domain drill

After a practice round, or after a real attempt using the percent-correct breakdown from your score report:

```text
My weakest areas are: {list domains or objectives with your scores}.
Build me a focused drill: for each weak objective, first explain the
concept in three sentences with a concrete example, then ask me two
scenario questions about it. Escalate difficulty if I answer correctly,
and re-explain from a different angle if I answer wrongly twice.
```

## Architect Foundations scenario rehearsal

Unique to [Architect – Foundations](../architect-foundations/README.md): the six scenarios are published, and four appear per sitting. Rehearse each one:

```text
The exam scenario is: {paste one of the six scenarios from the study page,
including its primary domains}. Generate 8 practice questions that this
scenario would plausibly frame, drawing only on its primary domains.
Include at least one question each about tool design, error handling, and
escalation. Quiz me one at a time with rationales.
```

## Rationale coach

The official sample rationales reward a specific skill: identifying which option addresses the stated constraint and why the others fail. Train it directly:

```text
Give me one scenario question at a time from the attached exam guide's
domains. I will answer AND explain my elimination reasoning for each
option. Grade both my answer and my reasoning: tell me where my
elimination logic differed from the strongest justification.
```

## Rules of engagement

- Generated questions calibrate your knowledge against the blueprint. They are not exam items, and treating any set of questions as "the real ones" is both a policy violation and a bad strategy, since the item bank is confidential and rotates.
- The blueprint is the boundary: if Claude drifts into topics outside the domains, pull it back. The official guide states that anything outside the blueprint is not on the exam.
- Verify anything surprising against the [official documentation](resources.md#documentation). A practice question is a study aid, not a source of truth.
- Do not post generated questions to the exam's discussion forums presented as real content, and never post real content anywhere. The [discussion rules](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/blob/main/.github/CONTRIBUTING.md#discussions) apply.

---

This page is the repository's recommendation. [Repository index](../README.md)
