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
#: Figures inside a dated changelog entry are claims about what shipped
#: at that time, not about what is true now, so holding them to the
#: current catalog would make them false. v1.3.0 really did ship notes on
#: all 21 official courses, because 21 was the whole catalog in July
#: 2026. Every present-tense page is still checked; the changelog says
#: in its own opening that its figures are as of each release.
SKIP_FILES = {"CHANGELOG.md"}

#: Counts in this repository's prose are written as words as often as digits,
#: and every pattern below once matched digits only. That is how three copies
#: of the certificates paragraph went on saying "twenty-eight courses" after
#: the catalog reached twenty-nine: nothing was looking at the spelled form.
_ONES = "one two three four five six seven eight nine".split()
_TENS = (("twenty", 20), ("thirty", 30), ("forty", 40), ("fifty", 50),
         ("sixty", 60), ("seventy", 70), ("eighty", 80), ("ninety", 90))
WORD_NUMS = {_word: _base for _word, _base in _TENS}
for _tens, _base in _TENS:
    for _i, _word in enumerate(_ONES, 1):
        WORD_NUMS[f"{_tens}-{_word}"] = _base + _i
SPELLED = "|".join(sorted(WORD_NUMS, key=len, reverse=True))


def as_int(token):
    """A count written either as digits or as words."""
    return int(token) if token.isdigit() else WORD_NUMS[token.lower()]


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

    # Spelled-out claims. Each is anchored on its surrounding words rather
    # than on "N courses" alone, because "twenty-eight badges across
    # twenty-seven courses" is a true statement about the badged courses and
    # a bare spelled-out rule would fail it.
    (rf"all\s+({SPELLED})\s+things\s+claude\s+academy\s+publishes",
     "published", "everything the Academy publishes, spelled out"),
    (rf"certification\s+program[\s\S]{{0,160}}?\*\*\s+({SPELLED})\s+courses",
     "published", "the course count after the gallery headline, spelled out"),
    (rf"(?:{SPELLED})\s+of\s+the\s+({SPELLED})\s+issued\s+a\s+completion",
     "published", "how many courses issued a badge, spelled out"),
    # Deliberately not guarded: "the catalog grew to twenty-seven" and its
    # siblings in the changelog. Those are dated entries recording what the
    # catalog held in that month, so they are right to disagree with today's
    # count, and a rule matching them failed three true statements at once.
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


def per_page_problems():
    """Each practice page's own count, against the questions it holds.

    The patterns above compare every count they find to one repository-wide
    total, which is right for the bank and wrong for a page that states its
    own. So a page saying "Fifty-five original practice questions" while
    holding fifty-seven matched nothing: the phrase it used was the bank's
    phrase, and the spelled vocabulary stopped at forty in any case. Three
    pages were understating themselves when this was written.
    """
    spelled = (r"(?:Twenty|Thirty|Forty|Fifty|Sixty|Seventy|Eighty|Ninety)"
               r"(?:-(?:one|two|three|four|five|six|seven|eight|nine))?")
    out = []
    for path in sorted(ROOT.glob("*/practice-questions.md")):
        text = path.read_text(encoding="utf-8")
        held = len(re.findall(r"^\*\*(\d+)\.", text, re.M))
        m = re.search(rf"\b({spelled}|\d+)\s+original\s+practice\s+questions",
                      text)
        if not m:
            out.append(f"{path.relative_to(ROOT)}: states no count of its own")
            continue
        said = as_int(m.group(1))
        if said != held:
            out.append(f"{path.relative_to(ROOT)}: says {m.group(1)} "
                       f"({said}), holds {held}")
        numbers = [int(n) for n in re.findall(r"^\*\*(\d+)\.", text, re.M)]
        if numbers != list(range(1, len(numbers) + 1)):
            out.append(f"{path.relative_to(ROOT)}: question numbers are not "
                       f"1 to {len(numbers)} in order")
    return out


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
        if (any(part in SKIP_DIRS for part in path.parts)
                or path.name in SKIP_FILES or not path.exists()):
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
                got = as_int(m.group(1))
                if got != want[key]:
                    line_no = text[:m.start()].count(chr(10)) + 1
                    frag = " ".join(m.group(0).split())
                    problems.append((path.relative_to(ROOT), line_no, got,
                                     want[key], desc, frag))

    page_problems = per_page_problems()
    if page_problems:
        print(f"\n  {len(page_problems)} practice-page count problem(s):")
        for line in page_problems:
            print(f"    {line}")
        return 1
    print(f"  {len(list(ROOT.glob('*/practice-questions.md')))} practice pages "
          "state a count that matches what they hold")

    if problems:
        print(f"\n  {len(problems)} course-count problem(s):")
        for rel, n, got, exp, desc, frag in problems:
            print(f"    {rel}:{n}: {frag!r} says {got}, expected {exp} ({desc})")
        return 1

    print(f"  {checked} course-count claim(s) all match guide/courses.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
