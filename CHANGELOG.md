# Changelog

Every release of this repository, newest first. Each entry is what shipped
with that release in its own words; the full notes, and the companion PDF
and offline editions attached to the recent ones, are behind each version
number.

Figures inside an entry are as of that release. v1.3.0 shipping notes on
all 21 official courses was true in July 2026, when 21 was the whole
catalog; there are 29 now. Current figures live on the pages themselves,
which are checked against the official sources on every push.

Versions are dated by their release, not by the exam revisions they cover.
The exams themselves changed on 7 December 2026, which is recorded in
[program changes](guide/program-changes.md) and, for the three papers that
were rewritten, in [the archive](archive/2026-11-edition/README.md).

To be told when a new one lands, watch this repository for releases. An
exam guide can be reissued without notice, and that is the only
notification here that reaches you before you sit the paper.

## [v1.23.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.23.0) - 2026-12-17

The exams are sat in English or Japanese, and from this release the blueprints
are here in both. Each paper now has a Japanese page carrying its domains and
weights in the words Anthropic prints in the Japanese edition of its guide, and
those guides are mirrored in the repository beside the English ones.

- A Japanese page for all five exams, reached from the site's 日本語 section or
  from a link on each English exam page. Every one carries that paper's facts,
  its blueprint domain by domain, and its official Japanese guide as a PDF.
  The two languages stay on separate pages with a switcher on each, so nothing
  arrives half translated.
- The domain names are lifted from the Japanese guides rather than translated,
  so the words on the page are the words on the paper. The build reads both
  editions together and stops if a Japanese blueprint and its English
  counterpart cease to agree, or if a guide's own exam code does not match the
  exam it is filed under.
- Sixteen official documents are now mirrored here and compared against
  Anthropic's copies on every push, up from eleven, the five Japanese exam
  guides being the difference.
- [What is verified, and how](guide/verification.md) lists every fact this
  repository checks, the official document behind it, and the commands to
  repeat any of it yourself. The page is generated from the checks, so it
  cannot claim one that does not run. Twenty-two run on every push.
- [The 60-second version](README.md) answers at the top of the README what
  most readers arrive asking: what this is, how many exams there are, which one
  to take, what it costs, how long it runs, and what passing takes.
- A practice question that looks wrong now has somewhere to go. A dispute form
  asks which question, what looks wrong, and the official source that settles
  it, so a correction arrives with its evidence.
- Typing an exam code anywhere on the site opens that exam: `ccaof`, `ccdvf`,
  `ccdvp`, `ccarf` or `ccarp`.
- The site itself reads better. Every button carries an icon and answers to
  hover and press, the navigation groups the archive and the Japanese pages,
  search results open with the term highlighted, and a link copied from a long
  page lands at the section you were reading rather than the top.

## [v1.22.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.22.0) - 2026-12-16

Every practice paper here is now dealt to its exam's published blueprint exactly,
domain for domain, so sitting one spreads your time the way the real paper
spreads its marks. The question bank grew to support it.

- All fifteen mock exams match their blueprint precisely: in each one, every
  domain holds the number of items its published weight earns at that length.
  The same apportionment deals the [full-length simulator](guide/exam-simulator.md),
  so a 70-item sitting is spread the way the real 70 items are.
- The bank holds 510 original questions, up from 486. Thirty were written for
  this release, and six older items that restated questions already in the set
  were retired.
- Every exam now holds at least thirty percent more questions in each domain
  than a full paper needs, so repeat sittings draw genuinely different papers
  rather than reshuffling one set.
- The new questions reach objectives the bank had not covered: cache-safe
  mid-conversation instruction changes, session forking, progressive tool
  discovery, containment for agent-written code, suites that mix deterministic
  assertions with model-graded checks, and under-acting as a named failure mode.
- Within an exam, no two questions restate the same decision, so working the
  [practice set](guide/practice.md) and then sitting a mock puts new material in
  front of you each time.
- [The README](README.md), the site, and the companion PDF now state what each
  paper matches: its exam's own item count and 120-minute clock, its blueprint
  mix, and a time budget computed from that exam's pace.
- Two build guards changed. A mock's mix is held to the blueprint exactly rather
  than to a tolerance, and a new check refuses any two questions in an exam that
  restate the same decision. Each was proved by breaking the file it reads.

## [v1.21.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.21.0) - 2026-12-16

This release adds a Japanese edition of the program summary, a page that turns a
mock exam score into the next thing to read, this changelog, and a security
contact. Two defects that had been quietly discarding content are fixed, and the
offline editions are now attached to every release and checked against the
repository, which is why the editions on v1.20.0 had gone stale.

- [Study by domain](guide/by-domain.md) maps every domain of all five blueprints
  to its weight, the number of questions written for it, and the study notes that
  cover it, heaviest first, so a score report points at a specific section.
- A [Japanese page](ja/README.md) covers the exams, the fees, the official
  Japanese guides, and how to sit a paper in Japanese. It is a separate page, not
  a mixed one: the study material stays in English, and both editions link each
  other and declare hreflang.
- Offline editions no longer open by offering the reader the book they are
  already holding. They carry the revision note instead, which is the part a
  reader studying from a downloaded copy needs.
- Releases now attach the five EPUB editions as well as the companion, verify
  that every download URL resolves, and fail if an attached file differs from the
  one in the repository.
- A security contact is published at
  [.well-known/security.txt](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/blob/main/.github/pages/site-root/.well-known/security.txt),
  checked for an unexpired date on every push.
- The architect professional study notes gained the domain they were missing.
  Six of seven sections were present and summed to 87 percent; nothing in the
  file mentioned Claude models, prompting, and context engineering, which the
  guide weights at 13 percent.
- Two defects fixed. The site assembler's rewrites used unescaped dots, so the
  pattern for `(../README.md)` also matched `(ja/README.md)` and rewrote the link
  to the Japanese edition; and the Pages artifact was built by an action whose
  tar excludes every dot-prefixed entry, which discarded the security contact
  while the build log said it had been copied and the workflow stayed green.
- The checks now hold every exam page's blueprint to the official guide as an
  ordered sequence of names and weights across all four shapes it is published
  in, rather than confirming each percentage appears somewhere.

## [v1.20.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.20.0) - 2026-12-12

Offline editions, a page the maintainer does not write, and two guards that close a defect class.

## [v1.19.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.19.0) - 2026-12-10

This release is the result of auditing the repository for the mistakes its guards were not built to find. Three of the four things below were sitting in published content and passing every check.

## [v1.18.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.18.0) - 2026-12-09

Two days after the December revision shipped, several things in this repository still described the exams it replaced. None of them were caught by a check, because the checks that would have caught them did not exist. This release fixes what was wrong and then builds the guards, which is the part that matters more.

## [v1.17.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.17.0) - 2026-12-09

The 7 December revision changed what the exams test. This release is the preparation rebuilt around that: study notes re-derived from the revised objectives rather than patched, the superseded edition kept and compared instead of deleted, and a new page that states every figure for all five papers in one place without a single one of them being typed by hand.

## [v1.16.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.16.0) - 2026-12-08

On 7 December 2026 Anthropic replaced three of the five Claude certification exams. This release is the cutover: the revised papers are the exams this repository describes, and the papers they replaced are kept as a dated record rather than quietly deleted.

## [v1.15.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.15.0) - 2026-11-30

Three of the five exams are rewritten on 7 December 2026, and this repository was describing all five from exam guides that had been superseded twice. Both halves of that are fixed here. The rest of the release is an audit: five independent passes over the facts, the website, the counts, the guards and the scripts, and the repairs they justified.

## [v1.14.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.14.0) - 2026-11-29

v1.13.0 finished the fifth certification. This release is about what a candidate does with it: a full-length exam simulator that runs under real conditions, a page answering the questions people actually search for, and a sweep that found four places still describing a four-exam program, one of them on the website's own front page.

## [v1.13.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.13.0) - 2026-11-29

The fifth certification arrived in v1.12.0 with a study guide, notes, a cheat sheet, and a first practice set. This release finishes it: Developer Professional now carries the same complete preparation package as the other four, and the pass that made it so also corrected several claims that had quietly stopped being true.

## [v1.12.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.12.0) - 2026-11-29

Anthropic published a fifth certification, **Claude Certified Developer – Professional (CCDV-P)**, and this release adds it to every part of the guide. The attached companion is rebuilt and now runs to 35 pages.

## [v1.11.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.11.0) - 2026-11-16

Payment and scheduling moved to Pearson on 12 November 2026, and several facts in this guide changed with it. The printable companion attached here is rebuilt from the corrected sources; the copy in the previous release predates all of it.

## [v1.10.2](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.10.2) - 2026-09-03

Three more Claude Academy badges, a badge count that is no longer the same number as the courses that hold one, and every mirrored document re-read from Anthropic today.

## [v1.10.1](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.10.1) - 2026-09-01

A wrong number on the companion's cover, a completion claim that undersold the work, and the facts behind the retake and renewal terms read off Anthropic's own pages rather than left unchecked.

## [v1.10.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.10.0) - 2026-08-31

A twenty-first Claude Academy badge, and the galleries rebuilt so a twenty-second cannot be missed.

## [v1.9.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.9.0) - 2026-08-30

Diagrams for the concepts that are hard to hold in prose, and a page for the distinctions these exams actually test.

## [v1.8.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.8.0) - 2026-08-29

Structured data for the credentials and the question bank, the full text for assistants, and three pages the program had no honest answer for.

## [v1.7.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.7.0) - 2026-08-29

The academy moved, the catalog grew, and every practice question was re-checked.

## [v1.6.1](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.6.1) - 2026-08-27

Fixes the badge count in the places v1.6.0 missed, and adds a check so it cannot be missed again.

## [v1.6.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.6.0) - 2026-08-27

The twentieth Claude Academy completion badge, and a verification pass behind it.

## [v1.5.1](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.5.1) - 2026-08-26

Verification pass against the official Anthropic sources, and the dates that follow from it.

## [v1.5.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.5.0) - 2026-08-25

The certificates page is rebuilt, the exam codes now appear everywhere a reader or a search engine would look for them, and the terms that bind a candidate are written out rather than left inside a PDF.

## [v1.4.1](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.4.1) - 2026-08-25

A correction release. Everything here was found by re-checking the repository against Anthropic's published sources, and two of the findings are mistakes v1.4.0 introduced.

## [v1.4.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.4.0) - 2026-08-25

This release adds the evidence behind the guide, and removes two things the last one stated without a source.

## [v1.3.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.3.0) - 2026-07-28

This release adds no new study material. Everything from v1.2.0 is still here: 320 practice questions, three mock exams per certification, 110 flashcards, the 33 page companion, and notes on all 21 official courses. What changed is that several things which looked correct were not, and the repository now proves them on every push rather than relying on care.

## [v1.2.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.2.0) - 2026-07-28

Everything needed to prepare for all four Anthropic Claude certifications, in one place. This release adds the practice material, the website, and the printable booklet to what was previously a documentation repository.

## [v1.1.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.1.0) - 2026-07-27

- Documentation website at <https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/>, built with MkDocs Material and deployed from CI on every push
- Twenty-first certificate, AI Fluency for pK-12 Educators, with preview and verification link
- Certificate gallery with previews and Skilljar verification links for all courses
- Decision, troubleshooting, retake, and support-routing diagrams across the README and guide pages, with a readable palette in light and dark themes
- Citation metadata: CITATION.cff and codemeta.json
- Anthropic and Claude logo artwork from Wikimedia Commons, with attribution
- Root reorganized: community files, assets, scripts, and tool configuration moved under .github, leaving certification folders, the guide, and certificates at the top level
- All commits signed and following a uniform message convention; the dated record of changes now lives in these release notes

## [v1.0.0](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases/tag/v1.0.0) - 2026-07-27

Initial release.

---

Facts last verified against the official sources on 2026-12-17. [Repository index](README.md)
