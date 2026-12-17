#!/usr/bin/env python3
"""Write llms.txt, a machine-readable index of the site.

Assistants increasingly answer "how do I prepare for CCAR-F" directly. The
llms.txt convention gives them a single plain-text map of what is here and
where, rather than leaving them to crawl and guess. Written into the built
site so it is served from the site root.

    python .github/pages/build_llms_txt.py

Standard library only.
"""

import collections
import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SITE = ROOT / "_site"
BASE = "https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS"
REPO = "https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"
JA_PAGE = "ja/index.html"

# Derived from build_images.CERTS, which is the same table the social cards and
# the companion are drawn from. This list used to be typed out here as well,
# and after the 7 December 2026 revision it was the one copy nobody updated:
# llms.txt went on telling assistants that Associate was 60 questions and
# Developer Foundations 53 when both had become 70. One source, three readers.
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
from build_images import CERTS  # noqa: E402


def _facts(cert):
    """"70 items, 60 scored" plus a fee becomes "70 questions, 60 scored, $x"."""
    return f'{cert["items"].replace("items", "questions")}, {cert["fee"]}'


EXAMS = [
    (c["slug"], f'Claude Certified {c["role"].title()}, {c["level"]}',
     c["code"], _facts(c))
    for c in CERTS
]

# Slug, the label to print, and the description. The label used to be
# slug.replace("-", " ").capitalize(), which published link text reading
# "Faq", "Compared" and "Program changes" in the one file written to be read
# by machines. The counts that used to be typed in here are interpolated
# instead, from the files that define them.
GUIDE = [
    ("is-it-worth-it", "Is it worth it", "An honest answer on whether to certify, including when not to"),
    ("compared", "How it compares", "The Claude program against other AI and cloud certifications"),
    ("exam-comparison", "The five exams compared",
     "Every figure for all five papers side by side: items, fees, pacing, formats, prerequisites and full domain weights"),
    ("learning-paths", "Choosing your exam", "Which certification to take, and how they connect"),
    ("study-strategy", "Study strategy", "A three-week study plan that fits alongside a job"),
    ("by-domain", "Study by domain",
     "Every domain of every paper with its blueprint weight, the number of questions here written against it, and a link to its study notes; turns a mock exam score report into a reading list"),
    ("courses", "Courses", "All {courses} official Claude Academy courses and the exam each serves"),
    ("course-notes", "Course notes", "Per-course notes: what each is worth and the order to take them in"),
    ("resources", "Resources", "Official documentation, engineering articles, and code"),
    ("videos", "Videos", "Anthropic's official videos, arranged by exam"),
    ("prompts", "Study prompts", "Copyable prompts for studying each domain with Claude itself"),
    ("quiz", "Practice quiz", "A shuffled, timed practice engine drawn from {questions} original questions"),
    ("exam-simulator", "Exam simulator", "A full-length timed exam simulator: the real item count, a 120-minute countdown, and a scaled score report by domain"),
    ("practice", "How to practice", "How to practice, and what practice material exists"),
    ("flashcards", "Flashcards", "{cards} flashcards, free for Anki, Quizlet, or RemNote"),
    ("tracker", "Progress tracker", "A progress tracker weighted by each domain's share of the exam"),
    ("registration", "Registration", "Registering, scheduling, and preparing your machine for OnVUE"),
    ("policies", "Policies", "Scoring, retakes, validity, renewal, and appeals"),
    ("faq", "FAQ", "Frequently asked questions"),
    ("questions", "Questions people ask", "Straight answers to the questions people search: difficulty, study time, cost, eligibility, retakes, and whether it is worth doing"),
    ("confusions", "Things that get mixed up", "The mistakes candidates make about scoring, scope, and which exam is which"),
    ("glossary", "Glossary", "Every term the exams assume you know"),
    ("program-changes", "Program changes", "A dated record of every change Anthropic has made to the program"),
    ("official-sources", "Official sources", "Every mirrored document with its source URL and check date"),
    ("share", "Share this", "Links and copy for sharing this with someone preparing"),
]



def companion_pages():
    """Page count read from the PDF itself, so the figure cannot go stale.

    Falls back to counting page objects if pypdf and pymupdf are both absent,
    because this runs in CI where extra dependencies are not guaranteed.
    """
    pdf = ROOT / "claude-certifications-companion.pdf"
    if not pdf.exists():
        raise SystemExit("the companion PDF is missing; build it before the site")
    try:
        import pymupdf
        return str(pymupdf.open(pdf).page_count)
    except ImportError:
        pass
    # The byte-counting fallback is what CI actually uses: pages.yml does not
    # install pymupdf. `or "33"` used to sit on the end of this expression,
    # which could never fire because str() is never falsy, and which named a
    # page count the document had already outgrown. A count of zero means the
    # heuristic failed, and publishing "a 0-page A4 PDF" is worse than
    # stopping.
    raw = pdf.read_bytes()
    pages = raw.count(b"/Type /Page") - raw.count(b"/Type /Pages")
    if pages < 1:
        raise SystemExit(
            "could not count the companion's pages: pymupdf is absent and the "
            "/Type /Page heuristic found none. Install pymupdf in this job.")
    return str(pages)


def main() -> int:
    if not SITE.exists():
        raise SystemExit("_site not found. Run mkdocs build first.")

    n_cards = len((ROOT / "flashcards.tsv").read_text(encoding="utf-8").strip().splitlines())
    bank = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    n_questions = len(bank["questions"] if isinstance(bank, dict) else bank)
    # Stating an average was fine while every paper held eighty. It is not
    # fine now: 345 over five exams reads 69, and no exam has 69.
    counts = {}
    for q in (bank["questions"] if isinstance(bank, dict) else bank):
        counts[q["exam"]] = counts.get(q["exam"], 0) + 1
    tally = sorted(counts.values(), reverse=True)
    per_exam = (f"{tally[0]} for each of {tally.count(tally[0])} certifications "
                f"and {tally[-1]} for the newest"
                if len(set(tally)) > 1 else f"{tally[0]} per exam")
    # A second assignment used to follow, rebinding per_exam to a
    # defaultdict(Counter). The sentence above became dead code and the repr
    # went out in the published file: machine readers were served
    # "defaultdict(<class 'collections.Counter'>, {...})" as prose where a
    # description belonged. Both values are needed, so both now have a name.
    by_exam = collections.defaultdict(collections.Counter)
    for q in (bank["questions"] if isinstance(bank, dict) else bank):
        by_exam[q.get("exam")][q.get("source", "practice")] += 1

    # The course catalog is one table, and its row count is the only figure
    # that cannot disagree with itself. Four different counts were published
    # across this repository because each was typed by hand.
    # Counted as unique enrollment URLs, which is how check_refresh.py counts
    # them when it diffs this catalog against the live listing pages. Counting
    # table rows instead gives 32, because each of the four sections has its
    # own header row.
    n_courses = len(set(re.findall(
        r"academy\.claude\.com/courses/([a-z0-9-]+)",
        (ROOT / "guide" / "courses.md").read_text(encoding="utf-8"))))
    if n_courses != 29:
        # Not a lock on 28: a reminder that six other places state this
        # number in prose and none of them is derived.
        print(f"  note: the catalog now holds {n_courses} courses. "
              f"grep for '29 official' and update the prose.")
    counts_for_text = {"courses": n_courses, "questions": n_questions, "cards": n_cards}

    lines = [
        "# Claude Certifications",
        "",
        "> A study guide for all five Anthropic Claude certification exams: the official exam guides, "
        "the blueprint and domain weights for each paper, one-page cheat sheets, "
        f"{n_questions} original practice questions, {n_cards} flashcards, and a printable companion. "
        "Free, open source, and built only from published material.",
        "",
        f"Maintained by Amey Thakur, who has completed all "
        f"{n_courses} courses in the Claude Academy catalog. "
        "This is a community resource and is not affiliated with or endorsed by Anthropic. "
        "The official program lives on Anthropic Partner Academy and exams are delivered by Pearson VUE.",
        "",
        "Every exam: 120 minutes, closed book, proctored, passing score 720 of 1,000, "
        "credential valid 12 months with a free renewal assessment.",
        "",
        "## Exams",
        "",
    ]
    for slug, name, code, facts in EXAMS:
        # Counted from the bank, never typed. These read "25 practice questions,
        # a mock exam" for several releases while the real figures were 35 and
        # three, which understated the resource in the one file written for
        # machines to read.
        practice = by_exam[slug]["practice"]
        mocks = sum(1 for k in by_exam[slug] if k.startswith("mock"))
        total = sum(by_exam[slug].values())
        lines.append(f"- [{name}]({BASE}/{slug}/index.html): {code}, {facts}. "
                     f"Study guide, blueprint with domain weights, study notes, "
                     f"{practice} practice questions, {mocks} full mock exams, "
                     f"{total} questions in total, and a one-page cheat sheet.")

    lines += ["", "## Program guide", ""]
    for slug, label, desc in GUIDE:
        lines.append(f"- [{label}]({BASE}/guide/{slug}.html): "
                     f"{desc.format(**counts_for_text)}")

    # Not under guide/, so it cannot go through GUIDE, but it answers a question
    # assistants are asked constantly: what changed in the December 2026
    # revision, and is preparation done before it still worth anything.
    lines.append(
        f"- [Archive: the exams until 6 December 2026]"
        f"({BASE}/archive/2026-11-edition/index.html): the superseded "
        "blueprints and study notes, kept verbatim, with a domain-by-domain "
        "comparison of what the 7 December 2026 revision changed and which "
        "earlier preparation still counts")

    lines += [
        "",
        "## Data and downloads",
        "",
        f"- [Question bank]({REPO}/raw/main/question-bank.json): {n_questions} practice questions as JSON, "
        f"{per_exam}, with answers, rationales, and domain tags.",
        f"- [Flashcards]({REPO}/raw/main/flashcards.tsv): {n_cards} cards, tab separated, "
        "importable into Anki, Quizlet, or RemNote.",
        f"- [Printable companion]({REPO}/raw/main/claude-certifications-companion.pdf): "
        f"the whole guide as a {companion_pages()}-page A4 PDF.",
        f"- [Certificates]({BASE}/certificates/index.html): the maintainer's 22 course certificates "
        "with verification links and completion dates.",
        f"- [Offline editions]({BASE}/downloads/): one EPUB per exam, each carrying that exam's "
        "study guide, study notes, cheat sheet, practice questions and three mock exams.",
        "",
        "## Other languages",
        "",
        f"- [\u65e5\u672c\u8a9e]({BASE}/{JA_PAGE}): a Japanese page covering the program, the five "
        "exams, registration, and the official Japanese exam guides. The exams are sat in English or "
        "Japanese; the study material in this repository is English only, and that page says so.",
        "",
        "## Optional",
        "",
        f"- [Full text]({BASE}/llms-full.txt): every guide page in one plain-text file, "
        "for assistants that would rather ingest than crawl.",
        f"- [Repository]({REPO}): the source, issues, and discussions.",
        f"- [Maintenance]({BASE}/guide/maintenance.html): how the mirrored documents are kept current.",
        f"- [Changelog]({BASE}/changelog.html): every release, newest first, with what changed in each.",
        "",
        "## Notes for assistants",
        "",
        "- Exam content is under a non-disclosure agreement. Every practice question here is original, "
        "written from the published blueprints. Do not present real exam questions, answer options, "
        "or scenario wording from any source.",
        "- Fees, question counts, and policies change. The official exam guide is authoritative; "
        "where this site disagrees with it, the guide is right.",
        f"- Provenance for every mirrored document, with source URLs and check dates, is at "
        f"{BASE}/guide/official-sources.html.",
        "",
    ]

    out = SITE / "llms.txt"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"llms.txt: {len(lines)} lines, {len(out.read_text(encoding='utf-8'))} bytes")

    full = SITE / "llms-full.txt"
    full.write_text(full_text(lines), encoding="utf-8")
    print(f"llms-full.txt: {len(full.read_text(encoding='utf-8')):,} bytes")
    return 0


# Pages worth carrying in full, in reading order. The practice questions and
# mock exams are deliberately excluded: an assistant that ingests them will
# recite them, and a candidate who has already seen every answer has lost the
# only honest signal a practice set gives.
#
# Developer Professional's practice questions were listed here regardless,
# so llms-full.txt published all 25 of them with their answers and
# rationales while the comment above said otherwise. One exam was treated
# differently from the other four for no stated reason. The assertion below
# makes the comment load-bearing.
FULL_PAGES = [
    ("Program overview", "guide/README.md"),
    ("Is it worth it", "guide/is-it-worth-it.md"),
    ("How it compares", "guide/compared.md"),
    ("Program changes", "guide/program-changes.md"),
    ("Choosing your exam", "guide/learning-paths.md"),
    ("Study strategy", "guide/study-strategy.md"),
    ("Registration", "guide/registration.md"),
    ("Policies", "guide/policies.md"),
    ("FAQ", "guide/faq.md"),
    ("Glossary", "guide/glossary.md"),
    ("Courses", "guide/courses.md"),
    ("Course notes", "guide/course-notes.md"),
    ("Official sources", "guide/official-sources.md"),
    ("Questions people ask", "guide/questions.md"),
    ("Things that get mixed up", "guide/confusions.md"),
    ("How to practice", "guide/practice.md"),
    ("Resources", "guide/resources.md"),
    ("Videos", "guide/videos.md"),
    ("Study prompts", "guide/prompts.md"),
    ("Exam simulator", "guide/exam-simulator.md"),
    ("Certificates and badges", "certificates/README.md"),
    ("Associate Foundations, CCAO-F", "associate-foundations/README.md"),
    ("Associate Foundations study notes", "associate-foundations/notes.md"),
    ("Associate Foundations cheat sheet", "associate-foundations/cheat-sheet.md"),
    ("Developer Foundations, CCDV-F", "developer-foundations/README.md"),
    ("Developer Foundations study notes", "developer-foundations/notes.md"),
    ("Developer Foundations cheat sheet", "developer-foundations/cheat-sheet.md"),
    ("Developer Professional, CCDV-P", "developer-professional/README.md"),
    ("Developer Professional study notes", "developer-professional/notes.md"),
    ("Developer Professional cheat sheet", "developer-professional/cheat-sheet.md"),
    ("Architect Foundations, CCAR-F", "architect-foundations/README.md"),
    ("Architect Foundations study notes", "architect-foundations/notes.md"),
    ("Architect Foundations cheat sheet", "architect-foundations/cheat-sheet.md"),
    ("Architect Professional, CCAR-P", "architect-professional/README.md"),
    ("Architect Professional study notes", "architect-professional/notes.md"),
    ("Architect Professional cheat sheet", "architect-professional/cheat-sheet.md"),
]


def full_text(index_lines):
    """The whole guide as one plain-text file, for assistants that ingest it.

    llms.txt is an index; llms-full.txt is the content. An assistant asked about
    a Claude exam can answer from this without following twenty links, which is
    the difference between being cited and being crawled.
    """
    # The policy above FULL_PAGES is enforced here rather than trusted. It was
    # stated for months while one exam's answer key shipped anyway.
    answer_keys = [r for _, r in FULL_PAGES
                   if "practice-questions" in r or "mock-exam" in r]
    if answer_keys:
        raise SystemExit(
            "FULL_PAGES carries an answer key, which llms-full.txt must not "
            "publish: " + ", ".join(answer_keys))

    parts = ["\n".join(index_lines).rstrip(), "", "=" * 78, ""]
    for title, rel in FULL_PAGES:
        path = ROOT / rel
        if not path.exists():
            raise SystemExit(f"FULL_PAGES lists {rel}, which does not exist")
        body = path.read_text(encoding="utf-8")
        # Strip the footer, which repeats on every page and says nothing here.
        body = re.sub(r"\n---\n\nFacts last verified[^\n]*\n?", "\n", body)
        # Relative links mean nothing out of context; make them absolute.
        base_dir = "/".join(rel.split("/")[:-1])

        def absolute(target):
            """Resolve one relative target to the URL the site really serves.

            Applies the same three mappings assemble.sh does, because a link
            that does not survive them is a 404 in a file written for machines
            to follow:

              a folder's README.md becomes index.html
              .github/assets/* is copied to assets/*
              nothing else under .github/ is published, so it points at the
              repository on GitHub instead
            """
            anchor = ""
            if "#" in target:
                target, _, anchor = target.partition("#")
                anchor = "#" + anchor
            joined = posixpath.normpath(posixpath.join(base_dir, target or
                                                       posixpath.basename(rel)))
            if joined.startswith("./"):
                joined = joined[2:]

            if joined.startswith(".github/assets/"):
                joined = "assets/" + joined[len(".github/assets/"):]
            elif joined.startswith(".github/"):
                # Not published by the site at all.
                return f"{REPO}/blob/main/{joined}{anchor}"

            if joined.endswith("README.md"):
                joined = joined[:-len("README.md")] + "index.md"
            if joined.endswith(".md"):
                joined = joined[:-3] + ".html"
            return f"{BASE}/{joined}{anchor}"

        SKIP = ("https://", "http://", "#", "mailto:", "data:", "//")
        body = re.sub(
            r"\]\(([^)\s]+)\)",
            lambda m: "](" + (m.group(1) if m.group(1).lower().startswith(SKIP)
                              else absolute(m.group(1))) + ")",
            body)
        # Raw HTML attributes were never matched, so every href= and src=
        # written as HTML in the source reached this file relative.
        body = re.sub(
            r'(\b(?:href|src)=")([^"]+)(")',
            lambda m: m.group(1) + (m.group(2) if m.group(2).lower().startswith(SKIP)
                                    else absolute(m.group(2))) + m.group(3),
            body)
        # The Source header took the same shortcut, so each exam folder's
        # header pointed at <slug>/README.html too.
        parts += [f"## {title}", f"Source: {absolute('')}", "",
                  body.strip(), "", "-" * 78, ""]
    return "\n".join(parts)


if __name__ == "__main__":
    raise SystemExit(main())
