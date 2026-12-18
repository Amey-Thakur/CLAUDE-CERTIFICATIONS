#!/usr/bin/env python3
"""Write the derived blocks that tell a reader what else exists for their exam.

Most people arrive on an exam page straight from a search engine, on
github.com rather than on the site, and leave without learning that an offline
EPUB of that exact page exists, that the practice engine will shuffle the
questions written for their paper, or that cloning the repository turns Claude
Code into an exam coach. Three things are generated from one source so the five
pages cannot drift apart:

  * a `resources` block on each exam page, naming only what the page's own
    opening paragraphs do not already link,
  * a `revisions` block on each exam page, stating which edition of the guide
    the page tracks and how a reader hears about the next one,
  * guide/by-domain.md, which maps every blueprint domain to the questions
    written for it, so a mock exam score report turns into a study plan.

Nothing here is typed twice. The exam facts come from build_images.CERTS, the
question counts from question-bank.json, the notes anchors from each notes.md,
and whether a paper was revised from whether its superseded guide is mirrored
next to the current one.

    python .github/scripts/build_exam_resources.py

Standard library only.
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
from build_images import CERTS  # noqa: E402

REPO = "https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"
SITE = "https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS"
RAW = f"{REPO}/raw/main"
COMPANION = f"{REPO}/releases/latest/download/claude-certifications-companion.pdf"

RES_START, RES_END = "<!-- resources:start -->", "<!-- resources:end -->"
REV_START, REV_END = "<!-- revisions:start -->", "<!-- revisions:end -->"

BY_DOMAIN = ROOT / "guide" / "by-domain.md"
JA = ROOT / "ja" / "README.md"
JA_EXAMS_START, JA_EXAMS_END = "<!-- ja-exams:start -->", "<!-- ja-exams:end -->"
JA_VER_START, JA_VER_END = "<!-- ja-verified:start -->", "<!-- ja-verified:end -->"
VERIFIED_RE = re.compile(
    r"Facts last verified against the official sources on (\d{4}-\d{2}-\d{2})")

# Where each block goes when the markers are not in the file yet. The resources
# block sits above the facts table, where somebody who landed from a search
# engine is still reading; the revisions block sits at the foot, under the
# horizontal rule that precedes the verified-on line.
RES_ANCHOR = "\n## Exam facts\n"
REV_ANCHOR = "\n---\n"

VERSION_RE = re.compile(r"\(version ([0-9.]+), effective ([^)]+)\)")
DOMAIN_HEADING_RE = re.compile(r"^## (.+?) \((\d+)%\)\s*$", re.M)
PIE_ROW_RE = re.compile(r'^\s*"(.+?)"\s*:\s*(\d+)\s*$', re.M)


def bank():
    """The question bank, grouped by exam and then by domain."""
    data = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    out = {}
    for q in data["questions"]:
        exam = out.setdefault(q["exam"], {"practice": 0, "mock": 0, "domains": {}})
        exam["practice" if q.get("source") == "practice" else "mock"] += 1
        exam["domains"][q["domain"]] = exam["domains"].get(q["domain"], 0) + 1
    return out


def anchor(heading, weight):
    """The id GitHub and MkDocs both generate for a notes heading.

    Verified against the built site rather than assumed: "## Output evaluation
    and quality control (20%)" becomes
    "output-evaluation-and-quality-control-20" in both renderers.
    """
    slug = f"{heading} {weight}".lower()
    slug = re.sub(r"[^a-z0-9 -]", "", slug)
    return re.sub(r"\s+", "-", slug.strip())


def notes_anchors(slug):
    """Domain name, lowercased, to (anchor, weight) in that exam's notes.

    Three of the five papers have notes organized under the blueprint domains.
    Developer - Professional is written thematically and Architect -
    Foundations around its six published scenarios, so for those two this is
    empty and the domain name stays plain text rather than becoming a dead
    link.
    """
    text = (ROOT / slug / "notes.md").read_text(encoding="utf-8")
    return {h.strip().lower(): (anchor(h.strip(), w), int(w))
            for h, w in DOMAIN_HEADING_RE.findall(text)}


def check_notes_cover_blueprint(slug, domains, anchors):
    """Notes arranged by domain must cover every domain, at its own weight.

    Without this the missing domain is invisible: the table below simply links
    the notes page instead of a section inside it, which looks deliberate.
    Architect - Professional shipped that way. Its notes carried six of seven
    domains, summing to 87% of the paper, and said nothing anywhere about
    Claude Models, Prompting, and Context Engineering, the remaining 13%.
    Anybody studying from that page alone was unprepared for an eighth of
    their exam and had no way to tell.
    """
    if not anchors:
        return
    missing = [n for n, _ in domains if n.strip().lower() not in anchors]
    if missing:
        raise SystemExit(
            f"{slug}/notes.md is arranged by domain but has no section for "
            + ", ".join(repr(m) for m in missing)
            + ". Either write it or stop arranging those notes by domain; a "
              "silently absent domain reads as a deliberate omission.")
    for name, weight in domains:
        _, heading_weight = anchors[name.strip().lower()]
        if heading_weight != weight:
            raise SystemExit(
                f"{slug}: the blueprint gives {name!r} {weight}% but its "
                f"notes heading says {heading_weight}%")


def page_domains(slug):
    """The domain names and weights the exam page itself publishes.

    Read from the page's own blueprint pie rather than from a list here, so
    the generated blocks cannot disagree with the chart two screens above
    them. verify_facts.py already holds that chart to the official guide.

    The pie and not the table: four of the five pages carry a numbered domain
    table as well, but Developer - Professional has only the chart and the
    prose, so a table reader would have skipped it. Scoped to the Skills
    measured section too, because matching weight rows anywhere in the file
    also caught the before-and-after tables under "What changed on 7 December
    2026", which publish superseded domain names beside their old weights.

    Returned heaviest first, which is the order the pie is written in and the
    order somebody deciding what to study next needs.
    """
    text = (ROOT / slug / "README.md").read_text(encoding="utf-8")
    section = re.search(r"^## Skills measured\s*$(.*?)(?=^## )",
                        text, re.S | re.M)
    if not section:
        raise SystemExit(f"{slug}/README.md: no Skills measured section")
    pie = re.search(r"pie showData\s*$(.*?)^```", section.group(1),
                    re.S | re.M)
    if not pie:
        raise SystemExit(f"{slug}/README.md: no blueprint pie to read")
    rows = PIE_ROW_RE.findall(pie.group(1))
    if not rows:
        raise SystemExit(f"{slug}/README.md: the blueprint pie has no slices")
    return [(name.strip(), int(weight)) for name, weight in rows]


def guide_version(slug, text):
    """The guide edition the page states it tracks."""
    m = VERSION_RE.search(text)
    if not m:
        raise SystemExit(
            f"{slug}/README.md: no '(version X.Y, effective ...)' to quote. "
            "The revisions block states which edition the page tracks and "
            "will not invent one.")
    return m.group(1), m.group(2)


def ask_claude_link(cert):
    """A claude.ai link that arrives with this exam's blueprint already typed.

    Anyone preparing for a Claude certification is by definition a Claude user,
    and the first thing most of them do is ask Claude to quiz them. Asked cold,
    Claude has no idea what this exam covers or how it is weighted, so the
    questions come out evenly spread over topics the paper does not weight
    evenly. This hands it the published blueprint, so a reader gets a session
    shaped like the real paper without typing any of it.

    The q parameter prefills the composer and waits: nothing is sent until the
    reader presses send, and they can edit the prompt first. Anthropic's help
    center documents it, requires it URL-encoded, and caps the text near 14,000
    characters, which is far above anything built here.
    """
    # The names in CERTS are this repository's short display forms, fit for a
    # table column. Anthropic's are longer, and the prompt says Anthropic
    # publishes them, so it must quote the published ones: question-bank.json
    # carries those, and CI holds them to the guides name by name.
    blueprint = json.loads(
        (ROOT / "question-bank.json").read_text(encoding="utf-8"))
    domains = blueprint["exams"][cert["slug"]]["domains"]
    weights = "\n".join(f"- {d['name']}: {d['weight']}%" for d in domains)
    items = re.findall(r"(\d+)", cert["items"])[0]
    prompt = (
        f"I am preparing for the Claude Certified "
        f"{cert['role'].title()} - {cert['level']} exam "
        f"({cert['code']}). Anthropic publishes this blueprint for it:\n\n"
        f"{weights}\n\n"
        f"The paper is {items} items in {PAPER_MINUTES} minutes. Please quiz "
        f"me one question at a time, drawing each domain in proportion to its "
        f"weight above, and after each answer tell me which domain it came "
        f"from and why the right answer is right. Use your own knowledge of "
        f"Claude and the Anthropic documentation, and do not invent exam "
        f"content: neither of us has seen the real paper."
    )
    return f"https://claude.ai/new?q={quote(prompt)}"


def resources_block(cert, counts):
    """What this exam has that its opening paragraphs do not already name.

    Deliberately narrow. The notes, practice questions, mock exams, cheat sheet
    and simulator are all linked in the first three paragraphs of every exam
    page; repeating them here would pad the page without helping anybody. The
    EPUB, the companion, the practice engine and the Claude Code commands are
    linked nowhere on any exam page, which is the gap this closes.

    Three bullets rather than a paragraph. The first draft was one block of
    about 140 words, which is complete and almost unreadable on a phone, where
    a good share of this page's readers are.
    """
    slug = cert["slug"]
    title = f'{cert["role"].title()} {cert["level"]}'
    epub = f'{RAW}/downloads/{slug}-study-guide.epub'
    total = counts["practice"] + counts["mock"]
    return "\n".join([
        "**Also here for this exam.**",
        "",
        f'- **Offline.** [The {title} study guide as an EPUB]({epub} '
        f'"The {title} study guide as an EPUB") packages this page, the study '
        f'notes, the cheat sheet, all {counts["practice"]} practice questions '
        f'and all three mock exams into one file for an e-reader or a phone, '
        f'with nothing to install and no network needed. '
        f'[The printable companion]({COMPANION} "The printable companion for '
        f'this repository, as a PDF") does the same in print, for all five '
        f'exams at once.',
        f'- **Online.** [The practice engine]({SITE}/guide/quiz.html) '
        f'shuffles the {total} questions written for this paper, so the '
        f'answers cannot be remembered by position, and '
        f'[study by domain](../guide/by-domain.md) turns a mock exam score '
        f'report into the next thing to read.',
        f'- **In Claude Code.** Clone the repository and open Claude Code '
        f'inside it for six commands that read the blueprint below directly: '
        f'`/cert:prep-plan {slug}` drafts a schedule, `/cert:diagnostic` '
        f'finds the weakest domains, `/cert:drill` quizzes on one of them, '
        f'`/cert:mock` sits a timed paper, `/cert:score-check` reads a real '
        f'score report back against the domain weights, and '
        f'`/cert:weekly-plan` turns that into the next week of study.',
        f'- **日本語で受験する場合.** '
        f'[{cert["code"]} の日本語ページ](../ja/{slug}.md '
        f'"This exam in Japanese, built from Anthropic\'s Japanese exam '
        f'guide") carries this blueprint in the words Anthropic prints in '
        f'the Japanese edition of the guide, and that guide itself is '
        f'mirrored beside this page as '
        f'[exam-guide-ja.pdf](exam-guide-ja.pdf "The official Japanese exam '
        f'guide in force, as a PDF"). The exam is sat in either language.',
        f'- **In Claude, right now.** '
        f'[Ask Claude to quiz you on this blueprint]({ask_claude_link(cert)} '
        f'"Opens claude.ai with this exam\'s domains and weights already in '
        f'the message box") opens a conversation with the domains and weights '
        f'below already typed, so the questions you get are spread the way the '
        f'real paper is. Nothing is sent until you press send, and you can '
        f'edit the prompt first.',
    ])


def revisions_block(cert, version, effective, superseded):
    """How a reader learns that the paper they are studying for has changed.

    An exam guide is reissued without notice, and a candidate studying the
    superseded edition has no way to know. Saying what this repository does
    when that happens, and naming the mechanism that carries the news, is
    worth more to a reader than any request for attention.
    """
    if superseded:
        middle = (
            'The edition it replaced is mirrored at '
            '[exam-guide-2026-11.pdf](exam-guide-2026-11.pdf "The superseded '
            'November 2026 exam guide, as a PDF") and the notes written '
            'against it are kept in [the archive]'
            '(../archive/2026-11-edition/README.md), so a revision never '
            'quietly overwrites what you studied.')
    else:
        middle = (
            'The revision of 7 December 2026 left this paper unchanged, so '
            'anything studied for it still applies exactly; '
            '[the archive](../archive/2026-11-edition/README.md) records '
            'what moved on the three papers that were rewritten. Superseded '
            'editions are mirrored rather than deleted, so a revision never '
            'quietly overwrites what you studied.')
    return (
        f'**When this exam changes.** This page tracks exam guide version '
        f'{version}, effective {effective}. {middle} Every figure here is '
        f'reconciled against the published guide on each change by the checks '
        f'in this repository, each change is listed in '
        f'[the changelog](../CHANGELOG.md), and each is shipped as a release. '
        f'Watching the repository for releases is how to be told when the '
        f'next revision lands, before you sit the paper against notes that '
        f'have aged.')


def splice(path, text, start, end, body, fallback_anchor):
    """Replace a marked region, inserting the markers first time round."""
    if start not in text or end not in text:
        if fallback_anchor is None:
            raise SystemExit(f"{path}: {start} / {end} markers are missing. "
                             "This page is hand-written and says where its "
                             "generated parts go; it is not given them.")
        if fallback_anchor not in text:
            raise SystemExit(f"{path}: no {start} markers and no "
                             f"{fallback_anchor.strip()!r} to insert before")
        block = f"{start}\n\n{body}\n\n{end}\n"
        return text.replace(fallback_anchor, f"\n{block}{fallback_anchor}", 1)
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n\n{body}\n\n{end}{tail}"


def apportion(weighted, total):
    """Items per domain, by largest remainder, summing exactly to total.

    The simulator used to shuffle the whole pool and take the first N, which
    deals the pool's proportions rather than the blueprint's. Measured on the
    bank as it then stood, Architect - Foundations gave its heaviest domain
    anywhere from 10 to 22 items on a 60-item paper that publishes 27%, and
    Developer - Foundations over-weighted one domain by five items. A paper
    whose whole claim is that it matches the real one has to match its shape
    as well as its length, and the per-domain score report is only study
    guidance if the proportions are the ones the real report will use.
    """
    raw = [(name, total * weight / 100) for name, weight in weighted]
    out = {name: int(value) for name, value in raw}
    short = total - sum(out.values())
    for name, _ in sorted(raw, key=lambda row: -(row[1] - int(row[1])))[:short]:
        out[name] += 1
    return out

MOCK_START = "<!-- mock-conditions:start -->"
MOCK_END = "<!-- mock-conditions:end -->"
MOCK_ANCHOR = "\n---\n"

# What each paper's own mock should say after the shared conditions. Kept here
# rather than in the files so the generator owns the whole paragraph and a
# stale sentence cannot survive a change to the exam.
MOCK_TAIL = {
    "associate-foundations":
        "Answer every question, since unanswered items score zero. Flag "
        "anything you are unsure of and return to it.",
    "developer-foundations":
        "Answer every question, since unanswered items score zero.",
    "developer-professional":
        "Answer every question, since unanswered items score zero.",
    "architect-foundations":
        "The real exam presents 4 scenarios drawn from the published 6; this "
        "mock samples across all of them.",
    "architect-professional":
        "Answer every question, since unanswered items score zero.",
}


# Every published exam guide states the same 120 minutes.
PAPER_MINUTES = 120


def mock_conditions(cert, items_here):
    """The conditions paragraph for one mock, in the real paper's own terms."""
    nums = [int(n) for n in re.findall(r"(\d+)", cert["items"])]
    paper, minutes = nums[0], PAPER_MINUTES
    seconds = minutes * 60 / paper
    budget = round(items_here * seconds / 60)

    mix = ("Its mix is the published blueprint's, domain for domain, so the "
           "time you spend here is spread as the real paper spreads it.")

    return (
        f"**How to take it.** {items_here} questions, {budget} minutes, "
        "closed book: no notes, no documentation, no Claude. That budget is "
        f"the real paper's own pace, {paper} items in {minutes} minutes, "
        f"which is {seconds:.0f} seconds an item. " + mix + " " +
        MOCK_TAIL[cert["slug"]] + " Score yourself with the "
        "[key](#answer-key) and the [readiness "
        "table](#interpreting-your-score) afterwards."
    )


def mock_drift(slug, source, blueprint, questions):
    """How far one mock's composition is from its apportioned share."""
    here = [q for q in questions
            if q["exam"] == slug and q["source"] == source]
    have = {}
    for q in here:
        have[q["domain"]] = have.get(q["domain"], 0) + 1
    share = apportion(blueprint, len(here))
    # The worst single domain, not the sum. Differences cancel, so a sum is
    # always even and "within one item" could never be stated as a sum of one.
    return (max((abs(have.get(name, 0) - share[name])
                 for name, _ in blueprint), default=0), len(here))


def write_mock_conditions(cert, blueprint, questions):
    """Replace the conditions paragraph in each of an exam's mock papers."""
    touched = []
    for n in (1, 2, 3):
        path = ROOT / cert["slug"] / f"mock-exam-{n}.md"
        if not path.exists():
            raise SystemExit(f"{path.relative_to(ROOT)} does not exist")
        text = original = path.read_text(encoding="utf-8")
        drift, items_here = mock_drift(cert["slug"], f"mock-{n}",
                                       blueprint, questions)
        if drift:
            raise SystemExit(
                f"{path.relative_to(ROOT)}: one domain is {drift} item(s) away "
                "from its published share. Every mock is dealt to the "
                "blueprint exactly, and each says so on its own page, so the "
                "mix is fixed rather than described.")
        body = mock_conditions(cert, items_here)

        # First time through there are no markers, and the paragraph the
        # generator is taking over is still there in prose: take it out, so
        # the page does not end up stating its conditions twice.
        if MOCK_START not in text:
            text = re.sub(r"^\*\*How to take it\.\*\*.*?\n\n", "",
                          text, count=1, flags=re.S | re.M)
        text = splice(path, text, MOCK_START, MOCK_END, body, MOCK_ANCHOR)
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            touched.append(str(path.relative_to(ROOT)))
    return touched


def japanese_blocks(rows):
    """The two generated regions of the Japanese page.

    The page itself is written by hand, because a machine translation of a
    study guide is worth nothing to somebody sitting an exam on it. What is
    generated is the part that would otherwise rot: the figures, which come
    from the same table the English pages use, and the verified-on date, which
    is read from the English README so that bumping one bumps both.
    """
    labels = {
        "associate-foundations": "Associate – Foundations",
        "developer-foundations": "Developer – Foundations",
        "developer-professional": "Developer – Professional",
        "architect-foundations": "Architect – Foundations",
        "architect-professional": "Architect – Professional",
    }
    table = ["| 試験 | コード | 問題数 | 受験料 | 対象 | 英語版 |",
             "| --- | --- | --- | --- | --- | --- |"]
    for cert, _, _, _ in rows:
        slug = cert["slug"]
        items = cert["items"]
        # "70 items, 60 scored" and "60 items" are the two shapes in the table.
        if "scored" in items:
            total, scored = re.findall(r"\d+", items)
            count = f"{total}問（うち採点対象{scored}問）"
        else:
            count = f'{re.findall(r"[0-9]+", items)[0]}問（すべて採点対象）'
        table.append(
            f'| [{labels[slug]}]({slug}.md) | {cert["code"]} | '
            f'{count} | {cert["fee"]} | {JA_AUDIENCE[slug]} | '
            f'[English](../{slug}/README.md) |')
    exams = "\n".join(table)

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = VERIFIED_RE.search(readme)
    if not m:
        raise SystemExit(
            "README.md has no 'Facts last verified ... on YYYY-MM-DD' line to "
            "read the Japanese page's verified-on date from")
    verified = (
        "---\n\n"
        f"公式資料との最終照合日: {m.group(1)}。"
        "[English version of this repository](../README.md)")
    return exams, verified


# Who each paper is for, in Japanese. The English audience lines in CERTS are
# written for the social cards and are too terse to translate directly.
JA_AUDIENCE = {
    "associate-foundations": "Claudeを業務で使う非エンジニア職",
    "developer-foundations": "Claudeプラットフォーム上で開発するエンジニア",
    "developer-professional": "本番環境でClaudeを運用するエンジニア",
    "architect-foundations": "実装方針を判断する実務者",
    "architect-professional": "全社規模の本番システムを設計・統括するアーキテクト",
}


def by_domain_page(rows):
    """guide/by-domain.md: every blueprint domain and what covers it here.

    A mock exam report names the domains where marks were lost. Until now the
    only thing that turned that into a reading list was /cert:score-check,
    which needs Claude Code; most readers do not have the repository cloned.
    """
    out = [
        "<!-- Generated by .github/scripts/build_exam_resources.py. Edit that, "
        "not this file: a change made here is overwritten on the next build "
        "and fails CI in the meantime. -->",
        "",
        "# Study by domain",
        "",
        "A mock exam report tells you which domains you lost marks in. It does "
        "not tell you what to read next. Every domain of every paper is below, "
        "with its weight, how many of this repository's questions are written "
        "against it, and where its study notes are.",
        "",
        "Weights are the published blueprint weights, so a domain carrying 20% "
        "of the paper is worth four times the study of one carrying 5%. The "
        "question counts are what this repository has written, which is "
        "deliberately close to those weights but not identical to them.",
        "",
    ]
    for cert, domains, anchors, counts in rows:
        slug, code = cert["slug"], cert["code"]
        title = f'{cert["role"].title()} – {cert["level"]}'
        total = sum(n for _, _, n in domains)
        out += [
            f"## {title}",
            "",
            f"{code}, {cert['items']}. "
            f"[Study guide](../{slug}/README.md) · "
            f"[Study notes](../{slug}/notes.md) · "
            f"[Cheat sheet](../{slug}/cheat-sheet.md) · "
            f"[Practice questions](../{slug}/practice-questions.md)",
            "",
            "| Domain | Weight | Questions here | Study notes |",
            "| --- | :---: | :---: | --- |",
        ]
        for name, weight, count in domains:
            key = name.strip().lower()
            if key in anchors:
                where = f"[That section](../{slug}/notes.md#{anchors[key][0]})"
            else:
                where = f"[Study notes](../{slug}/notes.md)"
            out.append(f"| {name} | {weight}% | {count} | {where} |")
        out += [
            f"| **Total** | **100%** | **{total}** | |",
            "",
        ]
        if not anchors:
            out += [
                "The notes for this paper are not arranged by domain. "
                + ("Architect – Foundations is examined through six published "
                   "production scenarios, and its notes follow those instead."
                   if slug == "architect-foundations" else
                   "They are arranged around the distinctions the objectives "
                   "keep returning to, which cut across several domains at "
                   "once."),
                "",
            ]
    out += [
        "## How to use this after a mock exam",
        "",
        "1. Sit a [mock exam](../README.md#the-certifications) or the "
        "[full-length simulator]"
        f"({SITE}/guide/exam-simulator.html), which reports percent correct "
        "by domain.",
        "2. Take the two or three domains with the lowest percentages, and "
        "among those start with the one carrying the most weight. A domain at "
        "50% correct and 20% of the paper costs ten marks; the same score on "
        "a 5% domain costs two and a half.",
        "3. Read that domain's study notes above, then redo its questions in "
        "[the practice engine]"
        f"({SITE}/guide/quiz.html), which shuffles them so the answers cannot "
        "be remembered by position.",
        "4. Re-sit the simulator only after the reading, not instead of it. "
        "Repeating a paper teaches its items rather than its blueprint.",
        "",
        "With the repository cloned and Claude Code open inside it, "
        "`/cert:score-check` does the arithmetic in step 2 and "
        "`/cert:weekly-plan` turns it into a schedule.",
        "",
        "---",
        "",
        "Generated by [`build_exam_resources.py`]"
        "(https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/blob/main/"
        ".github/scripts/build_exam_resources.py) from the published "
        "blueprints and the question bank. "
        "[Repository index](../README.md)",
        "",
    ]
    return "\n".join(out)


def main():
    counts_by_exam = bank()
    changed, rows = [], []
    questions = json.loads(
        (ROOT / "question-bank.json").read_text(encoding="utf-8"))["questions"]

    for cert in CERTS:
        slug = cert["slug"]
        readme = ROOT / slug / "README.md"
        text = original = readme.read_text(encoding="utf-8")
        counts = counts_by_exam.get(slug)
        if not counts:
            raise SystemExit(f"{slug}: no questions in the bank")

        epub = ROOT / "downloads" / f"{slug}-study-guide.epub"
        if not epub.exists():
            raise SystemExit(
                f"{epub.relative_to(ROOT)} does not exist, and the resources "
                "block would link a download that is not there. Run "
                "build_epub.py first.")

        version, effective = guide_version(slug, text)
        superseded = (ROOT / slug / "exam-guide-2026-11.pdf").exists()

        text = splice(readme, text, RES_START, RES_END,
                      resources_block(cert, counts), RES_ANCHOR)
        text = splice(readme, text, REV_START, REV_END,
                      revisions_block(cert, version, effective, superseded),
                      REV_ANCHOR)
        if text != original:
            readme.write_text(text, encoding="utf-8", newline="\n")
            changed.append(str(readme.relative_to(ROOT)))

        anchors = notes_anchors(slug)
        domains = []
        for name, weight in page_domains(slug):
            count = counts["domains"].get(name)
            if count is None:
                raise SystemExit(
                    f"{slug}: the page publishes the domain {name!r} but no "
                    "question in the bank is tagged to it. Either the table "
                    "or the tagging is wrong.")
            domains.append((name, weight, count))
        if sum(w for _, w, _ in domains) != 100:
            raise SystemExit(
                f"{slug}: the published domain weights sum to "
                f"{sum(w for _, w, _ in domains)}%, not 100%")
        check_notes_cover_blueprint(
            slug, [(n, w) for n, w, _ in domains], anchors)
        changed += write_mock_conditions(
            cert, [(n, w) for n, w, _ in domains], questions)
        rows.append((cert, domains, anchors, counts))

    page = by_domain_page(rows)
    if not BY_DOMAIN.exists() or BY_DOMAIN.read_text(encoding="utf-8") != page:
        BY_DOMAIN.write_text(page, encoding="utf-8", newline="\n")
        changed.append(str(BY_DOMAIN.relative_to(ROOT)))

    exams, verified = japanese_blocks(rows)
    ja = original_ja = JA.read_text(encoding="utf-8")
    ja = splice(JA, ja, JA_EXAMS_START, JA_EXAMS_END, exams, None)
    ja = splice(JA, ja, JA_VER_START, JA_VER_END, verified, None)
    if ja != original_ja:
        JA.write_text(ja, encoding="utf-8", newline="\n")
        changed.append(str(JA.relative_to(ROOT)))

    total = sum(sum(n for _, _, n in d) for _, d, _, _ in rows)
    print(f"  exam resources: {len(CERTS)} pages, "
          f"{sum(len(d) for _, d, _, _ in rows)} domains, {total} questions mapped")
    for path in changed:
        print(f"  wrote {path}")
    if not changed:
        print("  nothing changed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
