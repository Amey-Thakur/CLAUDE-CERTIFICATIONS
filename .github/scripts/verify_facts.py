#!/usr/bin/env python3
"""Check the repository's exam facts against the official PDFs it mirrors.

Every page here carries a "facts last verified" date. That date is a claim, and
bumping it without re-reading the sources would be the exact failure this
repository exists to avoid: a confident assertion nobody checked.

So this reads the figures straight out of the mirrored exam guides and compares
them to what the markdown says. Run it before touching any verification date.

    python .github/scripts/verify_facts.py

Needs pymupdf. Exits non-zero if any published figure is missing from the docs
or disagrees with them.

What is checked, and what is not. The exam guides carry the exam codes, item
counts, duration, cut score, fees and domain weights, so all of those are
compared. The retake intervals, the twelve-month validity, the renewal terms and
the delivery and badging platforms are published on Anthropic's certification
pages rather than in any mirrored PDF, so this cannot reach them; they are
listed at the end with the sentence that carries each one, quoted from those
pages, so re-checking is reading a few short paragraphs rather than a search.
"""

import re
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:
    print("  pymupdf is required: pip install pymupdf")
    sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_comparison import domains  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent

TRACKS = {
    "associate-foundations": "CCAO-F",
    "developer-foundations": "CCDV-F",
    "developer-professional": "CCDV-P",
    "architect-foundations": "CCAR-F",
    "architect-professional": "CCAR-P",
}

# Published on Partner Academy rather than in any mirrored PDF, so this script
# cannot reach them. They are not unverified: each was read off Anthropic's own
# certification policy and FAQ pages on 16 December 2026, and the sentence that carries
# it is quoted here so the next check knows what it is looking for.
#
# The two page names are data rather than a comment because check_refresh.py
# reads them from here: it fetches both pages and confirms every sentence below
# is still on them, which is the one part of this file's closing claim that can
# be checked by a script instead of by eye.
OFFICIAL_PAGES = {
    "policies": "https://anthropic-partners.skilljar.com/page/policies-certifications",
    "faq": "https://anthropic-partners.skilljar.com/page/faq-certifications",
}

CONFIRMED_ON_THE_SITE = [
    ("retake intervals of 14, 30 and 90 days",
     "14 days after your first failed attempt, 30 days after your second, "
     "and 90 days after your third"),
    ("credential validity of 12 months",
     "Certifications are valid for 12 months from the date you earn them"),
    ("free renewal assessment",
     "you can renew it for free by passing an open-book online assessment on "
     "Anthropic Partner Academy"),
    # Reworded on the policies page at the cutover of 12 November 2026, from
    # "delivered through Pearson VUE" to "delivered through Pearson". The fact
    # did not change, only the name used for the provider.
    ("Pearson delivery",
     "Scheduling, exam delivery, and results stay with Pearson"),
    # Added 29 November 2026. Japanese arrived across the program in
    # November and four of the five exam pages went on saying English
    # alone for weeks, because nothing here was watching the sentence
    # that says otherwise.
    ("exam languages",
     "The exam is available in English and Japanese only"),
    ("Credly badging",
     "On June 30, 2026, certification moved to Pearson for exam delivery and "
     "to Credly for digital badging"),
    ("four attempts per exam in a rolling 12 months",
     "You can take the same exam up to four times in any 12-month period"),
]

# Held here when a fact is true but not published anywhere citable.
#
# The four-attempt ceiling used to live here. It was searched for on
# 3 Sep 2026 across both public pages and all three mirrored policy PDFs and
# was in none of them. On 5 Sep 2026 the policies page began stating it outright,
# so it moved up to the sourced list. Nothing is unsourced at present.
HELD_BY_THE_ACCOUNT_HOLDER = []


def text_of(pdf):
    return "\n".join(page.get_text() for page in pymupdf.open(pdf))


def official(track):
    """Pull the published figures out of one exam guide."""
    t = text_of(ROOT / track / "exam-guide.pdf")
    lines = [ln.strip() for ln in t.splitlines()]

    facts = {"code": None, "items": None, "minutes": None, "cut": None,
             "fee": None, "weights": []}

    m = re.search(r"\b(CC[A-Z]{2}-[FP])\b", t)
    facts["code"] = m.group(1) if m else None

    # The four original guides print the item count on its own line. The
    # Developer - Professional guide, published November 2026, instead writes
    # "70, of which 60 are scored and 10 are unscored items", so a bare isdigit
    # check found nothing and the count read as None. The number recorded is
    # the total presented, which is what a candidate sits.
    for i, ln in enumerate(lines):
        if ln == "Number of items":
            for nxt in lines[i + 1:i + 4]:
                if nxt.isdigit():
                    facts["items"] = int(nxt)
                    break
                m = re.match(r"(\d+),\s*of which", nxt)
                if m:
                    facts["items"] = int(m.group(1))
                    break
            break

    m = re.search(r"(\d+)\s*minutes", t)
    facts["minutes"] = int(m.group(1)) if m else None

    m = re.search(r"[Ss]caled score of (\d{3})", t)
    facts["cut"] = int(m.group(1)) if m else None

    m = re.search(r"\$\s?(\d+)\s*USD", t)
    facts["fee"] = int(m.group(1)) if m else None

    # Two shapes appear across the five guides: "Domain 1: Name (14%)" and a
    # table form carrying one decimal place.
    facts["weights"] = [float(x) for x in
                        re.findall(r"Domain \d+:[^(\n]{3,80}\((\d{1,2}(?:\.\d)?)%\)", t)]
    if not facts["weights"]:
        facts["weights"] = [float(x) for x in re.findall(
            r"Domain\s*\d[^\n]{0,70}?\|?\s*(\d{1,2}\.\d)%", t)]
    if not facts["weights"]:
        # A third shape. The blueprint table extracts one cell per line, so
        # a row reads number, then name, then a whole-number percentage.
        # Architect Foundations is the only guide laid out this way, and
        # because the two patterns above miss it this script reported it as
        # having no published weights. It publishes five, summing to 100,
        # and they were going unchecked.
        facts["weights"] = [float(x) for x in re.findall(
            r"\n\d\n[A-Z][^\n]{3,70}\n(\d{1,2})%", t)]
    return facts


REVISED_PDF = "exam-guide-2026-11.pdf"
REVISED_HEADING = "## What changed on 7 December 2026"


def revised_official(track):
    """The figures published in the edition this exam replaced, or None.

    Before 7 December 2026 this read the forthcoming revision and checked it
    against a forward-looking section. The revision has happened: the revised
    guide is exam-guide.pdf and the main check covers it, so this now reads
    the superseded edition and checks the historical section instead. Without
    that, the before-and-after tables on each exam page would be the one part
    of the repository nothing verifies.
    """
    pdf = ROOT / track / REVISED_PDF
    if not pdf.exists():
        return None
    t = text_of(pdf)
    facts = {"items": None, "scored": None, "weights": {}}

    m = re.search(r"(\d+),\s*of which\s*(\d+)\s*are scored", t)
    if m:
        facts["items"], facts["scored"] = int(m.group(1)), int(m.group(2))

    # Two layouts. Most guides print "<name>\n<n>%"; the superseded Developer
    # - Foundations guide prints "Domain N: <name> (n.n%)" with a decimal,
    # which the first pattern misses entirely.
    for m in re.finditer(r"^(.{6,72}?)\s*\n\s*(\d{1,2})%\s*$", t, re.M):
        name = " ".join(m.group(1).split())
        if name and not name[0].isdigit():
            facts["weights"][name] = int(m.group(2))
    if not facts["weights"]:
        for m in re.finditer(r"Domain \d+:\s*([^(\n]{3,80}?)\s*\((\d{1,2}(?:\.\d)?)%\)", t):
            facts["weights"][" ".join(m.group(1).split())] = float(m.group(2))
    return facts


def revised_pages():
    """Every revised figure has to appear in that exam's December section.

    Nothing checked these at all. The section is isolated first, so a weight
    cannot be satisfied by the current blueprint printed further up the page.
    """
    problems, checked = [], 0
    for track in TRACKS:
        want = revised_official(track)
        if not want:
            continue
        page = ROOT / track / "README.md"
        text = page.read_text(encoding="utf-8")
        if REVISED_HEADING not in text:
            problems.append(
                f"{track}: has {REVISED_PDF} but its README has no "
                f"'{REVISED_HEADING}' section, so what the paper replaced is "
                f"unrecorded")
            continue
        section = text.split(REVISED_HEADING, 1)[1].split("\n## ", 1)[0]

        # The superseded papers scored every item, so there is no split to
        # check: only the item count they carried.
        if want["items"] and not shown(want["items"], section):
            problems.append(
                f"{track}: the superseded guide published {want['items']} "
                f"items, absent from the December section")
        checked += 1

        if not want["weights"]:
            problems.append(f"{track}: no revised weights could be read from {REVISED_PDF}")
            continue
        if sum(want["weights"].values()) != 100:
            problems.append(
                f"{track}: revised weights read from the PDF sum to "
                f"{sum(want['weights'].values())}, not 100, so the extraction is wrong")
        for name, weight in sorted(want["weights"].items()):
            checked += 1
            # "Solution Design & Architecture" became "Solution Design and
            # Architecture" in the revision, and the comparison table uses one
            # name column for both editions, so compare on a normalized form.
            def plain(s):
                return (s.lower().replace(" & ", " and ").replace(",", "")
                        .replace("  ", " ").strip())

            if plain(name) not in plain(section):
                problems.append(
                    f"{track}: the superseded guide listed domain '{name}', "
                    f"missing from the December section")
            else:
                # Two table shapes are in use. One lists the revised weight
                # alone; the other lists current and revised side by side, so
                # the row carries two percentages and the revised one is last.
                row = next((ln for ln in section.splitlines()
                            if plain(name) in plain(ln) and "%" in ln), None)
                found = re.findall(r"(\d{1,2}(?:\.\d)?)%", row or "")
                if not found:
                    problems.append(
                        f"{track}: revised domain '{name}' appears in the "
                        f"December section with no weight beside it")
                elif float(found[0]) != float(weight):
                    problems.append(
                        f"{track}: '{name}' was {weight}% before the revision, "
                        f"the December section says {found[0]}%")
    return problems, checked


def docs_for(track):
    """Every markdown page that states facts for this track.

    Only this track's own pages. The root README and the site's index page
    used to be appended here as well, which quietly disabled most of this
    script: both carry a row for every exam, so every figure any exam shares
    with another -- 60, 120, 720, 125, 175 -- was found in the blob no matter
    what this track's own pages said. Rewriting Developer Foundations' three
    pages to charge $99 still passed, because $125 appears in the root table
    for Architect Foundations.

    Those two shared pages are checked by rows instead, in shared_tables().
    """
    out = ""
    for name in ("README.md", "notes.md", "cheat-sheet.md"):
        p = ROOT / track / name
        if p.exists():
            out += p.read_text(encoding="utf-8")
    return out


# The display name each exam is given in the two certification tables.
DISPLAY = {
    "associate-foundations": "Associate – Foundations",
    "developer-foundations": "Developer – Foundations",
    "developer-professional": "Developer – Professional",
    "architect-foundations": "Architect – Foundations",
    "architect-professional": "Architect – Professional",
}

SHARED_TABLES = ("README.md", ".github/pages/index.md")


def shared_tables():
    """Check the certification table on each page that lists all five exams.

    These tables are the first thing a reader sees, and nothing checked them
    row by row. The site's copy had carried four rows since the fifth exam
    shipped: Developer Professional was absent from the published front page
    while appearing in the flowchart ten lines below it.
    """
    problems = []
    for relative in SHARED_TABLES:
        path = ROOT / relative
        if not path.exists():
            problems.append(f"{relative}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        for track, code in TRACKS.items():
            name = DISPLAY[track]
            row = re.search(rf"^\|\s*{re.escape(name)}\s*\|([^\n]*)$", text, re.M)
            if not row:
                problems.append(
                    f"{relative}: no table row for {name}; the table lists "
                    f"{len(re.findall(r'^\| [A-Z][a-z]+ – ', text, re.M))} "
                    f"of {len(TRACKS)} certifications")
                continue
            cells = [c.strip() for c in row.group(1).split("|")]
            f = official(track)
            if code not in cells[:2]:
                problems.append(f"{relative}: {name} row does not carry {code}")
            if str(f["items"]) not in cells[:3]:
                problems.append(
                    f"{relative}: {name} row does not carry {f['items']} "
                    f"questions, which is what the guide publishes")
            if not any(f"${f['fee']}" == c for c in cells[:4]):
                problems.append(
                    f"{relative}: {name} row does not carry ${f['fee']}, "
                    f"which is what the guide publishes")
    return problems


def shown(value, blob):
    """Is this figure written somewhere in the docs?"""
    s = f"{value:g}" if isinstance(value, float) else str(value)
    return re.search(rf"(?<![\d.]){re.escape(s)}(?![\d])", blob) is not None


def scenario_names():
    """The published scenarios, checked against the guide's own wording.

    Only Architect - Foundations publishes a scenario bank; the other four
    guides carry no "Scenario N:" heading at all. That exam draws four of the
    six at random, so rehearsing them by name is a real advantage and a
    paraphrase costs a candidate that. The repository used to carry six house
    paraphrases which disagreed with each other between files: scenario 4 was
    "Developer productivity agent" in the practice questions, "Developer
    productivity tooling" in the notes and the cheat sheet, and "Developer
    productivity tooling on the Agent SDK" in the README, where the guide
    says "Developer Productivity with Claude". Nothing watched them, because
    unlike every other fact in this file a scenario title is prose, not a
    figure.
    """
    problems, checked = [], 0
    for track in TRACKS:
        published = [name.strip() for _, name in re.findall(
            r"(?m)^Scenario (\d+):\s*(.+?)\s*$",
            text_of(ROOT / track / "exam-guide.pdf"))]
        if not published:
            continue
        docs = ("README.md", "notes.md", "cheat-sheet.md",
                "practice-questions.md")
        for rel in docs:
            body = (ROOT / track / rel).read_text(encoding="utf-8")
            for name in published:
                checked += 1
                if name not in body:
                    problems.append(
                        f"{track}/{rel}: does not name the published "
                        f"scenario '{name}'")
        # The reverse direction: every scenario prefix on a practice question
        # must be one of the six, so a seventh name cannot creep in beside
        # them and read as though the guide published it.
        used = {m.strip() for m in re.findall(
            r"(?m)^\*\*\d+\.\s*([^:*]+?):",
            (ROOT / track / "practice-questions.md").read_text(
                encoding="utf-8"))}
        for name in sorted(used - set(published)):
            problems.append(
                f"{track}/practice-questions.md: question prefix '{name}' is "
                f"not one of the {len(published)} published scenarios")
        print(f"  {track.replace('-', ' ')}: {len(published)} published "
              f"scenarios, each named verbatim in {len(docs)} documents")
    return problems, checked


def domain_lists():
    """Every exam page's blueprint, in all three places it is stated.

    Each page says the same thing three times: a weight table, a mermaid pie,
    and a numbered prose list. A reader takes any one of them as the
    blueprint, so all three are checked against the guide, and against each
    other by construction.

    Checked as a sequence rather than as a set, so a page cannot pass by
    naming the right domains in the wrong order or by pairing a real name
    with another domain's weight. The weight checks elsewhere in this file
    look for each published percentage somewhere in the prose, which a page
    listing 20% beside the wrong domain passes without complaint.

    The pie is drawn heaviest first, ties in guide order, because that is how
    a reader scans it; the other two follow the guide's own numbering.
    """
    problems, checked = [], 0
    for track in TRACKS:
        body = (ROOT / track / "README.md").read_text(encoding="utf-8")
        section = re.search(r"(?ms)^## Skills measured\n(.*?)(?=^## )", body)
        if not section:
            problems.append(f"{track}: README.md has no Skills measured section")
            continue
        block = section.group(1)

        want = [(name, float(weight)) for _, name, weight in domains(track)]
        by_weight = sorted(want, key=lambda p: (-p[1], [n for n, _ in want].index(p[0])))

        table = [(" ".join(n.split()), float(w)) for n, w in re.findall(
            r"(?m)^\| *\d+ *\| *([^|]+?) *\| *(\d+(?:\.\d+)?)% *\|", block)]
        pie = [(" ".join(n.split()), float(w)) for n, w in re.findall(
            r'(?m)^ *"([^"]+)" *: *(\d+(?:\.\d+)?) *$', block)]
        # Two prose shapes. Three pages run a numbered list of sentences,
        # "1. **Task Definition and Prompting.** Applying prompt structure
        # to ..."; the other two run a heading per domain that repeats the
        # guide's own wording, "**Domain 1: Agents and Workflows (17%)**",
        # and so states a weight a third time.
        prose = [(" ".join(n.split()), float(w)) for _, n, w in re.findall(
            r"(?m)^\*\*Domain (\d+): (.+?) \((\d+(?:\.\d+)?)%\)\*\*", block)]
        if not prose:
            prose = [(" ".join(n.split()), None) for n in re.findall(
                r"(?m)^\d+\. \*\*(.+?)\.\*\*", block)]

        shapes = [("weight table", table, want),
                  ("pie chart", pie, by_weight),
                  ("prose list", prose, want)]
        if not any(found for _, found, _ in shapes):
            problems.append(
                f"{track}: the Skills measured section states no domains in "
                f"any shape this check can read")
            continue
        # Developer Professional states its weights in the pie alone, with no
        # table, which is a layout choice rather than an omission. What must
        # not happen is a page stating its weights nowhere, or naming its
        # domains without describing them.
        if not (table or pie):
            problems.append(
                f"{track}: the Skills measured section states no domain "
                f"weights, in a table or a pie")
        if not prose:
            problems.append(
                f"{track}: the Skills measured section names domains but "
                f"describes none of them")

        for shape, found, expected in shapes:
            if not found:
                continue
            if [n for n, _ in found] != [n for n, _ in expected]:
                problems.append(
                    f"{track}: the {shape} names {[n for n, _ in found]}, "
                    f"and the guide gives {[n for n, _ in expected]}")
                continue
            for (name, got), (_, should) in zip(found, expected):
                # The prose list carries no weight of its own, and nothing
                # requires it to.
                if got is not None and got != should:
                    problems.append(
                        f"{track}: the {shape} gives '{name}' {got:g}% and "
                        f"the guide gives {should:g}%")
            checked += len(found)
    return problems, checked


def main():
    problems, checked = [], 0

    for track, expected_code in TRACKS.items():
        f = official(track)
        blob = docs_for(track)
        label = track.replace("-", " ")

        if f["code"] != expected_code:
            problems.append(
                f"{label}: guide reports code {f['code']}, repo expects {expected_code}")
        else:
            checked += 1

        for field, name in (("items", "item count"), ("minutes", "duration"),
                            ("cut", "cut score"), ("fee", "fee")):
            value = f[field]
            if value is None:
                problems.append(f"{label}: could not read the {name} from the guide")
                continue
            checked += 1
            if not shown(value, blob):
                problems.append(f"{label}: guide says {name} {value}, "
                                f"not found in the docs")

        if f["weights"]:
            total = round(sum(f["weights"]), 1)
            if not 99.0 <= total <= 101.0:
                problems.append(
                    f"{label}: published weights sum to {total}, not 100")
            for w in f["weights"]:
                checked += 1
                if not shown(w, blob):
                    problems.append(
                        f"{label}: weight {w:g}% is published but absent from the docs")
            print(f"  {label}: {expected_code}, {f['items']} items, "
                  f"{f['minutes']} min, cut {f['cut']}, ${f['fee']}, "
                  f"{len(f['weights'])} domains summing to {total}")
        else:
            print(f"  {label}: {expected_code}, {f['items']} items, "
                  f"{f['minutes']} min, cut {f['cut']}, ${f['fee']}, "
                  f"scenario-based, no published weights")

    # The structured data on the website publishes each exam's domains as
    # competencyRequired. Those names are read by search engines, so a typo
    # there is a wrong fact served to everybody, and nothing else checks them.
    try:
        sys.path.insert(0, str(ROOT / ".github" / "pages"))
        from finalize import COMPETENCIES  # noqa: PLC0415
    except Exception as e:  # noqa: BLE001
        problems.append(f"could not read COMPETENCIES from finalize.py: {e}")
    else:
        for track, code in TRACKS.items():
            published = [n.strip() for n in re.findall(
                r"Domain \d+:\s*([^(\n]{3,70}?)\s*[\(\n]",
                text_of(ROOT / track / "exam-guide.pdf"))]
            claimed = COMPETENCIES.get(code, [])
            if not published:
                continue
            checked += len(claimed)
            for name in claimed:
                if not any(name.lower() == p.lower() for p in published):
                    problems.append(
                        f"{track}: structured data claims domain '{name}', "
                        f"which the guide does not list")
            for p in published:
                if not any(p.lower() == c.lower() for c in claimed):
                    problems.append(
                        f"{track}: guide lists domain '{p}', missing from the "
                        f"structured data")

    scenario_problems, scenario_checked = scenario_names()
    problems.extend(scenario_problems)
    checked += scenario_checked

    domain_problems, domain_checked = domain_lists()
    problems.extend(domain_problems)
    checked += domain_checked

    problems.extend(shared_tables())
    revised_problems, revised_checked = revised_pages()
    problems.extend(revised_problems)
    checked += revised_checked

    print()
    for p in problems:
        print(f"  FAIL  {p}")
    if problems:
        print(f"\n  {len(problems)} disagreement(s) with the official guides.")
        return 1

    # The exam language is published on the FAQ page rather than in any
    # guide, so no figure check reaches it. These rows are checked here
    # instead, because the November correction was written up and never
    # applied to four of the five pages it described.
    disagree = []
    for slug in TRACKS:
        page = (ROOT / slug / "README.md").read_text(encoding="utf-8")
        row = re.search(r"^\| Language \| ([^|]+?) \|", page, re.M)
        if not row:
            disagree.append(f"{slug}: no Language row")
        elif row.group(1).strip() != "English and Japanese":
            disagree.append(f"{slug}: says {row.group(1).strip()!r}")
    if disagree:
        # This block used to end with problems.extend(disagree) and then fall
        # through to return 0, because the figure check above had already
        # consumed `problems`. The guard printed the disagreement it was
        # written to catch and passed the build anyway. It returns now.
        print("")
        print("  The exam is in English and Japanese only. These pages disagree:")
        for d in disagree:
            print(f"    {d}")
        print(f"\n  {len(disagree)} page(s) state the wrong exam language.")
        return 1
    print(f"  all {len(TRACKS)} exam pages agree on English and Japanese.")
    print(f"  {checked} published figures checked, all present and matching.")
    print("\n  Not in the mirrored PDFs. Read off Anthropic's certification "
          "policy and FAQ pages on 16 December 2026, and quoted in this file:")
    for item, quote in CONFIRMED_ON_THE_SITE:
        print(f"    - {item}")
        print(f"        \"{quote}\"")
    if HELD_BY_THE_ACCOUNT_HOLDER:
        print("\n  Not published anywhere public. Confirmed by the account holder:")
        for item in HELD_BY_THE_ACCOUNT_HOLDER:
            print(f"    - {item}")
    else:
        print("\n  Nothing is carried unsourced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
