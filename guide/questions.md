# Questions people actually ask

The [frequently asked questions](faq.md) page answers the official ones: what the policy says, what the fee is, how to register. This page answers the other kind, the ones typed into a search box at eleven at night by somebody deciding whether to bother.

Every answer here is straight. Where Anthropic has not published something, this page says so rather than guessing, because a confident wrong answer is worse than no answer.

Facts last verified against the official sources on 2026-12-08.

---

## Deciding whether to do it at all

**Is the Claude certification worth it?**

It depends on one thing: whether you are at a Claude Partner Network organization. If you are, the answer is usually yes, because the exam is cheap relative to most vendor certifications, four of the five count toward your organization's partner tier, and the material is genuinely the material. If you are not at a partner organization, you cannot sit the exam at all, and the honest answer is that the *courses* are worth your time and the credential is not currently available to you.

What it is not is a job guarantee. It is a signal that you have been through a defined body of knowledge, in a field where almost nobody can prove that yet. [Is it worth it](is-it-worth-it.md) works through the cost, the time and the cases where it is not.

**Is the Claude certification free?**

The learning is. The exam is not.

All 28 courses in the program are free to anyone on [Claude Academy](https://academy.claude.com/), with no partner account and no payment. The exams cost 99 to 175 US dollars before partner discounts.

That split is unusual and worth using deliberately: you can learn the entire syllabus for nothing and decide afterwards whether the credential is worth paying for, rather than paying first to create the pressure to study. [The course list](courses.md) has all 28 with what each one covers.

**Can anyone take the Claude certification?**

No, and this is the single most common disappointment. Registration requires a company email on a domain recognized in your organization's Claude Partner Network record. Personal addresses do not work. It is not open to the general public or to customers.

If your organization is not a partner, it can [apply](https://claude.com/partners). If it is a partner but your email is not recognized, that is a domain record issue, it takes 7 to 10 days to fix, and [registration and scheduling](registration.md) explains the route.

**My company is not an Anthropic partner. What can I actually do?**

Take the courses, which are free and open to you, and build something. Then if you join a partner organization later, you sit the exam already prepared rather than starting from zero.

Everything in this repository works without a partner account: the [study guides](../README.md#the-certifications), the [390 practice questions](quiz.md), the [183 flashcards](flashcards.md), the [exam simulator](exam-simulator.md) and the [printable companion](../README.md). Only the proctored exam is gated.

**Which Claude certification should I take first?**

Most people start with Claude Certified Associate, Foundations. It is the cheapest at 99 dollars, it assumes no coding, and its largest domain is output evaluation rather than anything technical.

But the roles are not a ladder. Associate is not a prerequisite for Developer, and Architect Foundations does not upgrade into Architect Professional. Pick by what you actually do: Associate if you work with Claude but do not build with the API, Developer if you write the integration, Architect if you design the system. [Learning paths](learning-paths.md) lays out all five side by side with their weights.

**Claude certification versus AWS, Azure or Google Cloud AI certifications?**

Different things. The cloud certifications test a platform's services; this one tests working with a model. The nearest comparison is the AI practitioner tier of those programs, and the Claude papers go considerably deeper on evaluation, grounding and agent design than those do.

Two practical differences: the Claude exams publish their domain weights to the percent, which most programs do not, and the preparation material is free, which most are not. [How it compares](compared.md) sets them out properly, including where the Claude program is weaker.

**Will this get me a job?**

By itself, no. No certification does.

What it does is settle a conversation. "I know how to use AI" is unfalsifiable and every candidate says it. A credential against a published blueprint, plus something you built, is checkable. The credential does the smaller half of that work.

---

## How hard it is, and how long it takes

**How hard is the Claude certification?**

Harder than people expect from the price, and easier than people expect from the title. The questions are scenario-shaped rather than recall-shaped: you are given a situation and asked which response is correct, and usually two of the four options are defensible until you read carefully.

The consistent trap is that people prepare for a prompting exam and sit an engineering one. Prompting is never the largest domain on any of the five blueprints, and on Claude Certified Developer, Professional it is [not a domain at all](../developer-professional/README.md#skills-measured).

**What is the pass rate?**

Anthropic does not publish one, and anybody who tells you a number is making it up.

What is published is the standard: a scaled score of 720 on a range of 100 to 1,000, criterion-referenced, which means you are measured against a fixed bar rather than against other candidates. There is no curve and no quota. [Policies](policies.md) has the scoring detail.

**How long should I study?**

For Associate Foundations, most people with working Claude experience need one to two weeks of evenings. For the Foundations papers in Developer or Architect, two to four. For either Professional paper, longer, and mostly because they test operational judgment that is hard to acquire by reading.

The better question is not how long but in what order. [Study strategy](study-strategy.md) has a three-week shape, and the rule that matters is to study the heaviest domain first, because on a scaled score a weak heavy domain costs you more than a strong light one gains back.

**Can I pass without hands-on experience?**

On Associate Foundations, probably, with enough study. On the others it is a bad bet. The questions describe systems failing in specific ways, and the right answer is often obvious to somebody who has watched it happen and genuinely ambiguous to somebody who has only read about it.

If you have no production experience, build one real integration before you book. Streaming, retries, timeouts and stop reasons in a project you actually run will teach you more than a month of reading, and they are the largest domain on the Developer paper.

**Do I need to know how to code?**

For Associate Foundations, no. It is written for people who work with Claude rather than build with it.

For both Developer papers, yes. For Architect Foundations, you need to read code and understand API behavior even if you do not write much. For Architect Professional, the coding matters less than the judgment about cost, governance and lifecycle.

---

## Preparing

**Is there an official practice exam?**

No. There was one on the previous platform and it was retired in the June 2026 migration to Pearson. The official sample questions inside each exam guide are the only official items that exist.

That absence is why this repository exists. It carries [390 original practice questions](quiz.md) with a rationale on every one, three timed mock exams for each of the five certifications, and a [full-length exam simulator](exam-simulator.md) that runs the real item count against a 120-minute countdown and reports a scaled score with percent correct by domain. All of it is written against the public blueprints, and none of it is exam content.

**Where can I find Claude certification dumps?**

You should not, and they would not help.

The exam is covered by a non-disclosure agreement that explicitly names study groups and online forums. Sharing or seeking real items is a violation that can invalidate your result and your credential. That is the integrity answer.

The practical answer is that dumps are a bad study method even when they are safe. These papers are scenario-based, the forms rotate, and memorizing an answer key teaches you nothing that transfers to a question worded differently. You will sit down to a paper you have not seen and have no method.

Original questions written against the published blueprint do transfer, because they drill the reasoning rather than the answer. That is what the [practice engine](quiz.md) and the [mock exams](practice.md) are for.

**What is actually on the exam?**

The blueprint in your certification's official exam guide, and nothing outside it. Each guide lists the domains with a published percentage weight and the task statements under each.

This repository mirrors all five guides with the date each was last checked, and condenses each into a study guide, notes and a one-page cheat sheet. Start at [the certification table](../README.md#the-certifications) and open yours.

**How many questions, and how long?**

120 minutes of testing for every exam, around 135 minutes of seat time once the agreement and the survey are counted. Item counts: 70 for Associate Foundations, Developer Foundations, Developer Professional and Architect Professional, of which 60 are scored on each, and 60 for Architect Foundations. Three of those moved to 70 on 7 December 2026 (see [what changes](program-changes.md#december-7-three-exams-are-rewritten)), 63 for Architect Professional.

Those counts mean the pace differs. Two minutes an item on Associate, closer to two and a half on Developer Foundations, under two on Developer Professional. Almost nobody works that out before the day, which is the argument for sitting the [simulator](exam-simulator.md) once at full length.

**Is it multiple choice?**

Multiple choice and multiple response. Each item states how many options to select, which is the single most useful line in the exam interface and the one people skim past. An item that says "select two" and gets one answer is wrong, not half right.

**Does the exam cover MCP? Prompt engineering? Agents?**

Model Context Protocol appears on Developer Foundations as part of Tools and MCPs at 10.6 per cent, and on Architect Foundations inside Tool design and MCP at 18. Prompt engineering appears on four of the five papers, never as the largest domain. Agents appear on every paper and dominate the two Professional ones.

The weights for every domain on every paper are in one place on [learning paths](learning-paths.md), which is the page to read before you plan an hour of study.

---

## Exam day

**Is it open book? Can I use Claude during the exam?**

No to both. Closed book, no notes, no documentation, no AI assistants, and no browser translation tools. Online proctoring watches for it.

**Online or at a test center?**

Your choice when you schedule. Online proctored through OnVUE is more convenient and more fragile: it depends on your machine, your network and a clear desk. A test center removes those variables and costs you the travel.

One practical difference most people miss: you can reschedule or cancel an online exam free until one hour before, but a test center exam needs 48 hours. [Registration and scheduling](registration.md) covers both, including the system test to run beforehand.

**What if my internet drops during an online exam?**

Reconnect and resume where possible; the proctor can usually restore the session. If it cannot be restored you contact Pearson VUE, which handles delivery incidents. Run [Pearson's system test](https://system-test.onvue.com/system_test?customer=pearson_vue&clientcode=ANTHROPIC&locale=en_US) on the machine and network you will actually use, not a different one.

**What ID do I need?**

Government-issued photo identification whose name matches your Pearson profile exactly. A mismatch at check-in means you do not test and the fee is forfeited, and a correction requested after a refused entry does not undo that. Fix the name the day you register rather than the day you sit.

---

## Afterwards

**What happens if I fail?**

You wait and retake. The waiting period grows with each attempt: 14 days after the first failure, 30 after the second, 90 after the third, with at most four attempts on one exam in a rolling 12 months. Each retake costs the full fee.

Failing one exam never blocks you from registering for a different one.

The useful part of a failure is the score report, which gives percent correct per domain. That breakdown is the most reliable study signal available to you, better than any practice score, because it is measured on the real instrument. Read it before you book anything.

**How long is the credential valid?**

12 months from the date you earn it. Renewal before it expires is free: an open-book, non-proctored assessment on Partner Academy that you can retake as often as you need. Let it lapse and you retake the full proctored exam at full price, so the renewal is worth a calendar reminder at month ten.

**Do I get a badge, and can I put it on LinkedIn?**

Yes. A Credly digital badge arrives by email after a pass, usually within minutes for an online exam, and it posts to LinkedIn from Credly directly.

One thing worth doing immediately: add a personal email to your Credly profile. The credential belongs to you rather than your employer, and a personal address is what keeps access to it when your work address stops working.

**Can I say I am certified in Claude?**

Say what the credential says. You hold, for example, Claude Certified Developer, Foundations, valid for 12 months. That is checkable and it is enough.

Avoid implying you are certified *by* Anthropic in a general sense, or that a course completion badge is a certification. They are different things on different systems: 28 free course badges on Claude Academy, five proctored certifications through Pearson with Credly badges. Conflating them is the quickest way to lose the credibility the credential bought you.

---

## About this repository

**Who made this and why should I trust it?**

It is maintained by [Amey Thakur](https://github.com/Amey-Thakur), it is free and open source, and it is not affiliated with Anthropic.

Trust it the way you should trust anything: by checking. Every figure in it is read from Anthropic's own published exam guides, which are mirrored here with their source URL and the date each was last checked. A program in the repository re-reads those PDFs and fails the build if a documented number stops matching, which is why every page carries a "facts last verified" date rather than an assurance.

Where the repository has been wrong, [program changes](program-changes.md) records it.

**Is this official?**

No. The official program lives on [Anthropic Partner Academy](https://anthropic-partners.skilljar.com/) and the exams are delivered by [Pearson VUE](https://www.pearsonvue.com/us/en/anthropic.html). This is a community study resource, and anything here that disagrees with an official page is wrong and worth [reporting](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/issues/new).

**What is in it?**

Study guides and the mirrored official exam guide for all five certifications, the maintainer's study notes, a one-page cheat sheet each, 390 original practice questions with rationales, three timed mock exams per certification, 183 flashcards that import into Anki, a progress tracker, a full-length exam simulator, and a 36-page printable companion for working on paper.

It exists three ways: [a repository to read](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS), [a website to search](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/), and one file to print.

**Something here is out of date.**

Please [open an issue](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/issues/new). The program changes and the date on each page is a claim that somebody checked, not that nothing moved since.

---

Facts last verified against the official sources on 2026-12-08. [Frequently asked questions](faq.md) · [Policies](policies.md) · [Study strategy](study-strategy.md) · [Repository index](../README.md)
