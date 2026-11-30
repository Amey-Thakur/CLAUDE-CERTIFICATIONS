# Maintenance guide

How this repository stays current. Written for maintainers and anyone submitting substantial pull requests.

## What must be kept true

The repository's value is that its facts match the official program. The volatile facts, and where they live:

| Fact | Lives in | Official source |
| --- | --- | --- |
| Prices, discounts, question counts | README, all five certification pages, FAQ | [Certifications page](https://anthropic-partners.skilljar.com/page/partner-certifications), exam guides |
| Exam guide versions and blueprints | Certification pages, mirrored PDFs | Exam guide PDFs on the certifications page |
| Policies: retakes, validity, renewal | guide/policies.md, guide/faq.md | [Policies page](https://anthropic-partners.skilljar.com/page/policies-certifications), policy PDFs |
| Course catalog | guide/courses.md, guide/course-notes.md | [All courses](https://anthropic-partners.skilljar.com/page/all-courses) |
| Prep paths | guide/learning-paths.md | [Prep courses](https://anthropic-partners.skilljar.com/page/claude-certification-exam-prep-courses) |
| OnVUE requirements | guide/registration.md | [Setup page](https://anthropic-partners.skilljar.com/page/computer-and-network-setup) |

Every page that states official facts carries a "facts last verified" date in its footer. Update that date only after actually re-checking the page's facts against the sources above. Pages that are this repository's own tooling or recommendation carry no date, because they assert nothing official to verify; their footers say so instead.

## Routine

**Weekly, automated.** The link-check workflow runs on a schedule and flags dead links. Treat a newly dead official link as a signal that Anthropic moved or changed something, not just as a link to fix. The same workflow runs `check_refresh.py`, which re-reads the six facts that are published on Anthropic's certification pages rather than in any mirrored PDF and confirms each is still worded as this repository quotes it. A link check can only establish that those pages answer at all.

**Monthly, manual.** Run the resource updater and review what changed:

```bash
python .github/scripts/update_resources.py
```

The script re-downloads every mirrored official PDF, verifies each file is a valid PDF, and reports which files changed by hash. If an exam guide changed, diff the exam facts (version, item counts, domains, weights, fees) against the matching documentation page, update the page, update its footer date, and note the change in the next release.

**Before moving a "facts last verified" date.** That footer claims the facts were re-checked on the day it names, so run all three of these and only then move it.

| Command | What it establishes |
| --- | --- |
| `python .github/scripts/verify_facts.py` | every figure published in the mirrored exam guides still matches the documentation |
| `python .github/scripts/update_resources.py --check` | no mirrored PDF has changed upstream |
| `python .github/scripts/check_refresh.py --links` | the seven quoted policy sentences are still on the pages they were read from, the published catalog still matches [courses.md](courses.md), and all 50 verification links resolve |

`check_refresh.py` reads the catalog as the union of `/all`, `/collections/ai-fluency` and the five `/products/*` pages, because a course can be live and absent from `/all`, and two of them are. Three of its behaviors are deliberate and worth knowing before trusting a green run. A listing page that returns no course links at all is reported as a failure to read the catalog rather than as a catalog with nothing new in it, because that is what a move to client-rendered cards would look like. A documented course missing from every listing is reported with whatever its own page answers, never assumed withdrawn. And exit 2 means a page could not be read, which is never the same thing as a fact having changed.

The date then moves in the footer of every page that states official facts, plus the `# Date:` comment in `CITATION.cff` and `dateModified` in `codemeta.json`. Three kinds of date must not move with it, because they record when something happened rather than when it was checked: `date-released` and `dateReleased`, which are the tag's publish date and are governed by `check_metadata.py`, and the badge issue dates in `certificates/badges/badges.json`. Touching the certificates gallery or [glossary.md](glossary.md) marks the companion stale, so rerun `build_companion.py --render`; where no text changed it reports "content unchanged, kept the committed file" and leaves the PDF byte-identical.

**When Anthropic announces changes.** Program changes have historically landed as dated cutovers (the June 30, 2026 move to Pearson and Credly; the November 12, 2026 move of payment and scheduling to Pearson). Dated facts like these are written into the pages deliberately so that stale ones are findable: search the docs for the current year to audit them.

## Regenerating the derived files

Most of what this repository ships is generated from a source somewhere else in it, so edit the source and rebuild rather than editing the output. Every script is standard library only.

`build_images.py` holds `CERTS`, the exam facts every other script and image is built from. Change an exam fact there, not in the outputs.

| Command | Reads | Writes |
| --- | --- | --- |
| `python .github/scripts/build_question_bank.py` | the practice and mock markdown in each exam folder | `question-bank.json` |
| `python .github/scripts/build_tracker.py` | `CERTS` | `.github/assets/tracker.json` |
| `python .github/scripts/build_flashcards.py` | `CERTS` and [glossary.md](glossary.md) | `flashcards.tsv`, `guide/flashcards.md`, `.github/assets/flashcards.json` |
| `python .github/scripts/build_images.py --render` | `CERTS`, which it defines | the roadmap, the five cheat sheets, the social preview |
| `python .github/scripts/build_extra_images.py --render` | shared helpers from `build_images.py`, `flashcards.tsv` | the eight supporting cards, both flashcard faces, the sample score report |
| `python .github/scripts/build_companion.py --render` | every image above, plus the glossary and the certificates gallery | `claude-certifications-companion.pdf` |
| `python .github/scripts/update_resources.py` | the official source URLs | the mirrored PDFs |

Each image script writes an SVG next to its PNG. The SVG is an intermediate the renderer consumes; nothing else reads it, and it is committed only so the vector artwork is available without running the script.

Rendering needs headless Chrome. Set `CHROME_PATH` if it is not on the path.

Order matters when several things change at once: question bank, then tracker and flashcards, then images, then the companion, because the companion embeds the images and reads the flashcard count.

Continuous integration regenerates the question bank, the tracker, and the flashcards on every push and fails if the committed files differ, so those three can never drift.

The images and the companion cannot be checked that way. They need a browser, and the companion is set in a font the runner does not have, so a re-render would differ byte for byte with nothing actually wrong. Instead, each render records what it was built from in `.github/assets/build-manifest.json`, and CI checks whether any of those inputs changed afterwards:

```bash
python .github/scripts/build_images.py --verify
```

If it reports something stale, run the three render commands above and commit the artifacts together with the updated manifest. The manifest is written automatically by `--render`, so there is nothing to maintain by hand.

## The companion PDF is machine-dependent

`companion.html` sets `font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif` and embeds no font files. Segoe UI exists on Windows, Helvetica Neue on macOS, and neither on the Linux runner, so CI falls back to a wider generic sans and every paragraph wraps one line further than it does on the machine that renders the committed PDF.

Two consequences worth knowing before editing a companion page:

- A page that fits locally can still overflow in CI. The layout check runs on Linux and is the stricter reader of the two; believe it over a clean local run. `The courses behind this companion` is the tightest page and has already failed this way once.
- The committed PDF is not reproducible across platforms. Rendering it on Linux and on Windows gives different line breaks, so `git diff` on that file is not evidence of a content change.

Leave several millimetres of slack on any page you edit rather than filling it to the local boundary. Embedding a font would remove the problem at the cost of licensing and roughly a megabyte, and has not been done.

## Editorial rules

- Facts and recommendations stay separated. Certification pages state official facts first and put advice under a clearly labeled preparation section.
- Every mirrored document keeps its source URL and last-checked date in [guide/official-sources.md](official-sources.md).
- Plain, formal prose. No emojis, no decorative badges, no marketing language, sentence case headings.
- Summaries of official text are rewritten, not copied. The mirrored PDFs carry the official wording.
- Every image has alt text. Tables stay narrow enough to read on a phone.
- File names are lowercase kebab-case throughout.

## Release strategy

The repository uses semantic-flavored [GitHub releases](https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/releases), with the change summary written in the release notes:

- **Major**: structural reorganization, or coverage of a new certification program area
- **Minor**: new documents, new mirrored PDFs, updated exam guide versions
- **Patch**: corrections, refreshed dates, link fixes

Tag releases as `vX.Y.Z`. A release is warranted whenever the mirrored PDFs change or a certification's facts change, so that anyone consuming the repository can pin a known-good state. Release notes carry the dated record of what changed, since commit messages are uniform by convention.

## Repository settings worth preserving

- Issues use the three templates (broken link or error, outdated content, resource suggestion); blank issues are disabled to keep reports actionable.
- Discussions are enabled and seeded; the participation rules live in [CONTRIBUTING.md](../.github/CONTRIBUTING.md#discussions). The non-negotiable rule is that real exam content is never shared, per the exam NDA.
- Workflows: lint (markdownlint and codespell) and link checking (lychee) run on pull requests, so contributions are self-checking.
- Dependabot watches both the pinned workflow actions and the pinned pip packages, and vulnerability alerts with automated security fixes are on.
- Secret scanning and push protection are on.
- `main` is protected, enforced on administrators: no force pushes, no deletion, and linear history only. Rewriting or losing the history is the one mistake that cannot be undone, and this repository's history has been rewritten once already.
- Status checks are deliberately **not** required to update `main`, because a required check blocks the push that would produce it and the maintainer commits directly. Checks still run on every push and pull request. If the work ever moves to a pull request flow, make them required then.

Every third-party action is pinned to a commit rather than a tag, because a tag can be moved to point at different code and these actions run with access to the repository. The version stays in a comment beside the pin so updates are still readable.

## The website

The site at [amey-thakur.github.io/CLAUDE-CERTIFICATIONS](https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/) is built from this repository on every push to main by the pages workflow. The repository stays the single source of truth: .github/pages/assemble.sh copies the certification folders, the guide, and the certificates into a build tree and adjusts the few links that would otherwise point outside the site, then MkDocs Material builds it using .github/mkdocs.yml. The landing page is .github/pages/index.md and the styling is .github/pages/extra.css.

When adding or renaming a page, add it to the nav section of .github/mkdocs.yml, or it will build without appearing in the site navigation.

## Takedown stance

The mirrored PDFs are Anthropic's property, republished here for candidate convenience with full attribution. If Anthropic or its representatives request removal, remove the files promptly, leave the source links in place, and note the change in the next release.

---

[Repository index](../README.md)
