# Exam simulator

A full-length practice exam under the real conditions: the item count your certification actually carries, 120 minutes counting down, flag and review, and a score report in the shape the real one takes.

This is the other half of the [practice engine](quiz.md). That one is a drill, five to twenty-five questions with the rationale after each. This is a sitting. Pacing sixty items across two hours is its own skill, separate from knowing the material, and it is the one most people have never rehearsed when they walk in.

> **This is a community study tool.** It is not an Anthropic product, not a Pearson VUE delivery, and a result here has no standing of any kind. Nothing you do on this page is transmitted anywhere. The official program is on [Anthropic Partner Academy](https://anthropic-partners.skilljar.com/) and the exams are delivered by [Pearson VUE](https://www.pearsonvue.com/us/en/anthropic.html).

<div id="exam-app" class="exam">
  <noscript>The simulator needs JavaScript. The written mock exams in each certification folder cover the same material on paper: <a href="../associate-foundations/mock-exam-1.md">Associate</a>, <a href="../developer-foundations/mock-exam-1.md">Developer Foundations</a>, <a href="../developer-professional/mock-exam-1.md">Developer Professional</a>, <a href="../architect-foundations/mock-exam-1.md">Architect Foundations</a>, <a href="../architect-professional/mock-exam-1.md">Architect Professional</a>.</noscript>
</div>

What you get at the end, as a downloadable card:

![Sample score report from the Claude certification exam simulator: 50 of 53 scored items correct on Developer Foundations, a scaled score of 949 against the 720 pass line, with correct over asked and percent correct for each of the eight domains, weakest first](../.github/assets/exam-simulator-report.png)

## The sequence

The simulator follows the shape of a real appointment rather than a quiz.

**Check in.** Pick the certification and read what is enforced. Four conditions have to be accepted before the button opens.

**Candidate agreement.** The real exam puts its terms in front of you before the testing clock starts, with a few minutes to accept, which is why seat time exceeds testing time. This does the same: five minutes, its own countdown, and your 120 minutes do not begin until you accept. Let it run out and it accepts for you.

**The paper.** Full screen, the countdown, flag and review, free movement between items.

**Review.** Every item as a grid, color-coded for answered, unanswered and flagged.

**Score report.** Pass or did not pass, a scaled score, percent correct by domain, and a record of the conditions you sat it under.

## What is enforced

| | |
| --- | --- |
| **Length** | The real item count for your exam date, not a sample. Through 6 December 2026: 60 for Associate Foundations, 53 for Developer Foundations, 70 for Developer Professional, 60 for Architect Foundations, 63 for Architect Professional. From 7 December, Associate Foundations, Developer Foundations and Architect Professional are each 70 items of which 60 are scored, and the simulator deals that paper automatically from the date. See [what changes](program-changes.md#december-7-three-exams-are-rewritten) |
| **The clock** | An absolute deadline, not a stopwatch. Closing the tab, reloading the page, or walking away does not pause it and does not give a second back. Reopen the page and the sitting resumes with the time that actually passed already gone |
| **No pause** | There is no pause control, because the real exam has none. The only exits are submitting and abandoning, and both are scored |
| **Full screen** | Required. Leaving it hides the paper behind a panel until you return, records the incident, and lets the clock run while you are outside |
| **Tab switching** | Leaving the window or hiding the tab is recorded, with a count by kind on your report |
| **Copying** | Copy, cut, paste, right click, print, save, find, view source and the developer shortcuts are intercepted during the sitting, and attempts are recorded |
| **Unscored items** | Developer Professional publishes that 10 of its 70 items do not count. Ten are picked at random, excluded from the score, and marked in the review afterwards. You are not told which during the sitting |
| **Scoring** | A scaled score on the 100 to 1,000 range with the 720 line, and percent correct for every domain, which is what the real report gives you |
| **Pacing** | The per-item pace is shown before you start: about two minutes on Associate, under two on Developer Professional |
| **One tab** | A sitting runs in one window. Opening a second tab closes the first behind a panel and records it, so two papers cannot run side by side |
| **The system clock** | The deadline is checked against a monotonic clock as well as the wall clock, and the shorter of the two wins. Winding the computer's clock back does not buy a minute, and the attempt is recorded |
| **Walking away** | Five minutes with no key and no click is recorded as an idle period |
| **Developer panels** | A panel docked beside the paper in full screen is recorded |
| **The camera, if you turn it on** | Optional and off by default. When on, the paper freezes if nobody is in front of the lens for fifteen seconds, and the absence is recorded |

## The briefing you cannot skip

Between the agreement and the paper, the simulator puts your own exam in front of you and makes you acknowledge it. Not conduct rules, which the agreement covers, but the nine things people find out at the worst possible moment:

- the pace in seconds an item, and which item number is the halfway marker at sixty minutes
- how many items count, and that you are not told which
- that there is no penalty for guessing and an unanswered item scores zero
- that the real paper mixes single-answer and multiple-response items, each stating how many to select
- that flagging costs nothing
- that you can change any answer until you submit, and the keyboard shortcuts for moving
- **what happens if the network drops or the browser dies**, here and on the real exam
- how to report an item that looks wrong, which is separate from an appeal and never counts against you
- what the score report gives you, and which part of it to read first

It is read inside the agreement's five minutes, so it costs nothing from your testing time.

## If something goes wrong mid-exam

**In this simulator.** The sitting lives in your browser. Close the tab, lose power, crash the browser: reopen the page and it resumes with every answer intact. The clock is not kept waiting, because that is what the real exam does to you.

**On the real exam.** An online session usually survives a reconnection and the proctor can restore it. If it cannot be restored, Pearson VUE handles the incident, not Anthropic. Run [Pearson's system test](https://system-test.onvue.com/system_test?customer=pearson_vue&clientcode=ANTHROPIC&locale=en_US) on the machine and network you will actually use, and read [registration and scheduling](registration.md) before the day.

## The camera check

Off unless you turn it on, and your browser will ask before anything starts.

When it is on, one frame at a time is drawn to a canvas inside this page, measured, and thrown away. **Nothing is recorded, nothing is stored, and nothing is sent anywhere**, by this page or by anyone else. There is no server to send it to.

It checks that a person is there, not who they are. Where your browser provides a face detector it uses it. Where it does not, all it can tell is that the lens is not covered, not dark, and not pointed at a still empty room. That is presence, not identity, and it would not survive a determined attempt to fool it.

If nobody is in view for fifteen seconds the paper freezes behind a panel, the absence is recorded, and the clock keeps running. Sit back in view and the paper returns.

## What cannot be enforced, and is not pretended

**There is no proctor.** No camera, no microphone, and nothing transmitted anywhere. This page cannot see your desk, your phone, your notes or a second machine. Every count it keeps is kept in your own browser and printed back to you.

**The question bank is public.** It is a JSON file in this repository, because the whole point of the repository is that you can read and check everything in it. Anyone can open it. That is not a loophole a static site can close, and a score obtained that way is a score about nothing.

The enforcement here exists to make accidental cheating hard and deliberate cheating a conscious decision. The rest is yours.

**The raw-to-scaled mapping is an approximation, and a stated one.** Anthropic publishes the range and the passing score. It does not publish how raw marks map onto that range, and real scaled scoring is equated across forms so a harder form needs fewer raw marks. This places your raw percentage linearly. That makes the number comparable between your own sittings and nothing more. Treat 720 here as a study target, not a prediction.

**Every item is single-answer.** The real papers include multiple-response items, and each one states how many options to select. The bank behind this page is single-answer throughout, so that particular reading skill is not exercised here.

**The questions are original.** They are written against the public blueprints and are not items from the live exam, which is covered by a [non-disclosure agreement](policies.md#confidentiality).

## How to get something out of it

**Sit it once before you think you are ready.** The first sitting teaches pace, not content. Almost everyone discovers they are either rushing or stranded with twenty items and eleven minutes.

**Do not look anything up.** A score produced with a second tab open tells you nothing you can act on, and the focus counter on your report will say so.

**Read the domain table before the answers.** The per-domain percentages are the only part of a real score report you can act on, and the habit of reading them first is worth forming now. Two or more misses clustered in one domain is your next study target; misses scattered evenly mean you need breadth rather than depth.

**Weigh the weak domain against the blueprint.** A domain worth 33.1 per cent and a domain worth 2.6 per cent do not deserve the same hour. The [learning paths](learning-paths.md) page carries every weight.

**Then go back to the drill.** Use the [practice engine](quiz.md) on the domain you lost, and the [flashcards](flashcards.md) on the facts you missed.

## On the command line

The same bank runs in a terminal, which is better for repeated drilling of one domain:

```bash
python .github/scripts/mock_exam.py --exam developer-professional --count 70 --seed 7
```

`--seed` reproduces a sitting exactly, which is the way to measure whether a week of study moved anything.

---

Facts last verified against the official sources on 2026-11-29. [Practice engine](quiz.md) · [Flashcards](flashcards.md) · [Progress tracker](tracker.md) · [Repository index](../README.md)
