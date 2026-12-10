#!/usr/bin/env python3
"""Course-count claims must match guide/courses.md.

This exists because the same mistake happened twice in one day. The catalog
grew from 28 courses to 29, and two numbers that should have moved did not: a
hardcoded list in build_llms_txt.py, and a sentence in the README. Nothing
checked either, because both were prose rather than data.

Several different numbers hide behind the word "courses" here, which is what
makes the mistake easy:

    29  courses Anthropic publishes            <- counted here, from courses.md
    29  courses the maintainer has taken       <- counted here, from courses.md
           (these two coincide today and must still be checked separately:
            they disagreed for one day in December, which is how the bug got in)
    27  course badges behind the certificates     (build_companion.py derives it)
    22  certificate PDFs in certificates/         (the files themselves)
    8   courses recommended for one exam          (per-exam, varies)

So this does not force one number everywhere. It matches specific phrasings
and checks each against the count that phrasing refers to. Matching on the
phrase rather than on keywords anywhere in the line is what lets it catch the
worst version of this bug: a sentence that states both numbers, correctly
spelled, with the two swapped.

Add a phrasing to PATTERNS when you write a new way of saying it.

    python .github/scripts/check_counts.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
COURSES = ROOT / "guide" / "courses.md"
SKIP_DIRS = {"_site", "site-src", ".git", "node_modules"}

# (regex, which count the captured number must equal, what the phrase means)
PATTERNS = [
    (r"(\d+)\s+official\s+courses?", "published", "official courses"),
    (r"(\d+)\s+courses?\s+in\s+the\s+Claude\s+Academy", "published",
     "courses in the Claude Academy"),
    (r"(?:out\s+of\s+the|of\s+the)\s+(\d+)\s+now\s+published", "published",
     "now published"),
    (r"all\s+(\d+)\s+(?:official\s+)?courses?\s+(?:are|in\s+the\s+catalog)",
     "published", "all courses in the catalog"),
    (r"(\d+)\s+courses?\s+(?:I\s+have\s+taken|I\s+took)", "taken",
     "courses the maintainer took"),
    (r"All\s+(\d+)\s+Claude\s+Academy\s+courses", "taken",
     "all Academy courses completed"),
    (r"has\s+all\s+(\d+)\s+with\s+what\s+each", "published",
     "the course list covers all of them"),
    (r"one\s+of\s+the\s+(\d+)\s+Academy", "published", "one of the Academy courses"),
    (r"(\d+)\s+courses?\s+in\s+the\s+program", "published", "courses in the program"),
    (r"completed\s+(\d+)\s+of\s+the\s+(?:\d+|\{n_courses\})", "taken",
     "completed N of M"),
    (r"(\d+)\s+original\s+(?:practice\s+)?questions", "questions",
     "original practice questions"),
    (r"\[(\d+)\s+practice\s+questions\]", "questions",
     "the link to the whole bank"),
    (r"sheets?,\s+(\d+)\s+practice\s+questions", "questions",
     "practice questions in a list of what the repository holds"),
    (r"(\d+)-question\s+bank", "questions", "the bank's size"),
    (r"bank\s+of\s+(\d+)\s+questions", "questions", "the bank's size"),
    (r"drawn\s+from\s+all\s+(\d+)\s+questions", "questions",
     "the bank's size"),
    (r"(\d+)\s+courses?\s+behind\s+these\s+certifications", "taken",
     "courses behind the certifications"),
]


def question_total():
    """How many questions the bank actually holds."""
    import json
    bank = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    return len(bank["questions"] if isinstance(bank, dict) else bank)


def counts():
    """(published, taken), counted from the courses table."""
    rows = []
    for line in COURSES.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0].lower() in ("course", ""):
            continue
        if set(cells[0]) <= set("-: "):
            continue
        rows.append(cells)
    assert rows, "no course rows found in guide/courses.md"
    return len(rows), sum(1 for r in rows
                          if "not yet taken" not in r[-1].lower())


def main():
    published, taken = counts()
    n_questions = question_total()
    want = {"published": published, "taken": taken, "questions": n_questions}
    print(f"  guide/courses.md: {published} published, {taken} taken")
    print(f"  question-bank.json: {n_questions} questions")

    compiled = [(re.compile(p, re.IGNORECASE), k, d) for p, k, d in PATTERNS]
    problems, checked = [], 0

    # Markdown is where most claims live, but not all of them: the page
    # descriptions, the site's own footer text and the citation metadata
    # each state a count too. Scanning only .md left three of the twelve
    # places that advertised the bank's size unchecked, so they would have
    # gone on saying 398 while every page a reader sees said otherwise.
    targets = (sorted(ROOT.rglob("*.md"))
               + [ROOT / ".github/pages/build_llms_txt.py",
                  ROOT / ".github/pages/finalize.py",
                  ROOT / ".github/pages/descriptions.json",
                  ROOT / "codemeta.json"])
    for path in targets:
        if any(part in SKIP_DIRS for part in path.parts) or not path.exists():
            continue
        text = path.read_text(encoding="utf-8")

        # Match across newlines, not line by line. Prose here is hard wrapped
        # and Python splits long strings, so a claim is regularly broken over
        # two lines; a per-line scan silently misses exactly those. Quotes are
        # blanked to spaces so adjacent string literals read as one phrase,
        # and the blanking preserves length so line numbers stay exact.
        if path.suffix == ".py":
            text = text.replace("f" + chr(34), "  ")
            text = text.replace(chr(34), " ").replace(chr(39), " ")

        for rx, key, desc in compiled:
            for m in rx.finditer(text):
                # A mock exam's own description says "15 original questions",
                # meaning that paper's fifteen, and it is right to. Match on
                # the description's key, not on the words "mock exam"
                # appearing nearby: the real claims about the bank say
                # "398 original practice questions, three mock exams for
                # every certification" in one breath, so excluding any line
                # that mentions a mock silenced four of them.
                nl = text.find("\n", m.end())
                line = text[text.rfind("\n", 0, m.start()) + 1:
                            len(text) if nl == -1 else nl]
                if re.match(r'\s*"[^"]*mock-exam-\d+\.md"\s*:', line):
                    continue
                checked += 1
                got = int(m.group(1))
                if got != want[key]:
                    line_no = text[:m.start()].count(chr(10)) + 1
                    frag = " ".join(m.group(0).split())
                    problems.append((path.relative_to(ROOT), line_no, got,
                                     want[key], desc, frag))

    if problems:
        print(f"\n  {len(problems)} course-count problem(s):")
        for rel, n, got, exp, desc, frag in problems:
            print(f"    {rel}:{n}: {frag!r} says {got}, expected {exp} ({desc})")
        return 1

    print(f"  {checked} course-count claim(s) all match guide/courses.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
