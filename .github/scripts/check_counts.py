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

import json
import re
import sys
from pathlib import Path


def readable_console():
    """Let this script print Japanese on a Windows console.

    The runner is UTF-8 and prints the Japanese findings fine. A Windows
    terminal defaults to cp1252, where the first Japanese character raises
    UnicodeEncodeError, so the check crashed instead of reporting what it
    had found.
    """
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


readable_console()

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


UNITS = ("zero one two three four five six seven eight nine ten eleven "
         "twelve thirteen fourteen fifteen sixteen seventeen eighteen "
         "nineteen").split()
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
        "seventy": 70, "eighty": 80, "ninety": 90}


def spelled_number(word):
    """A written-out number from one to ninety-nine, or None if it is a word.

    The first version of this check carried a list of three number words and
    reported success for every other one. Breaking a page from "thirty-seven"
    to "thirty-five" left the build green, because thirty-five was simply not
    in the list. A guard with a vocabulary has a hole in it the moment the
    number moves, so this reads the word instead of recognizing it.
    """
    word = word.lower()
    if word in UNITS:
        return UNITS.index(word)
    if word in TENS:
        return TENS[word]
    if "-" in word:
        tens, _, unit = word.partition("-")
        if tens in TENS and unit in UNITS[1:10]:
            return TENS[tens] + UNITS.index(unit)
    return None


def japanese_problems():
    """Figures on the Japanese pages must match the same sources.

    Every count check here reads English prose, so the Japanese page sat at
    "練習問題409問" while the bank passed 500, and contradicted itself three
    screens later with the right number. A reader sitting the exam in
    Japanese is reading the same repository and deserves the same arithmetic.
    """
    bank = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    total = len(bank["questions"])
    mocks = len(list(ROOT.glob("*/mock-exam-*.md")))
    expected = {"練習問題": (total, "問"), "模擬試験": (mocks, "回")}

    problems = []
    for path in sorted((ROOT / "ja").glob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"),
                                 1):
            for label, (want, unit) in expected.items():
                for found in re.finditer(rf"{label}(\d+){unit}", line):
                    if int(found.group(1)) != want:
                        problems.append(
                            f"{rel}:{n}: says {found.group(0)}, "
                            f"there are {want}")
    return problems


def button_icon_problems():
    """Every run-time button label must have an icon mapped to it.

    The buttons are built from their visible label, which keeps a label and
    its icon together, but says nothing when a script grows a new label. An
    unmapped label simply renders without an icon, which looks like an
    oversight and is invisible to every other check here.
    """
    pages = ROOT / ".github" / "pages"
    icons = (pages / "js" / "icon.js").read_text(encoding="utf-8")
    block = re.search(r"var ICONS = \{(.*?)\n  \};", icons, re.S)
    if not block:
        return ["icon.js: the ICONS table could not be read"]
    known = set(re.findall(r'"([^"]+)":\s*"[^"]+"', block.group(1)))

    problems = []
    for path in sorted((pages / "js").glob("*.js")):
        if path.name == "icon.js":
            continue
        text = re.sub(r"/\*.*?\*/", "", path.read_text(encoding="utf-8"),
                      flags=re.S)
        # Skips the fallback shim's own `function ccButton(el, ...)` line,
        # and stops at a brace so a match can never run on into a function
        # body: reading one picked up the "undefined" and "function" inside
        # the shim's typeof checks and reported them as button labels.
        for found in re.finditer(
                r'(?<!function )ccButton\(\s*el\s*,([^;{}]*?)\);',
                text, re.S):
            args = found.group(1)
            for label in re.findall(r'"([^"]{2,60})"', args):
                if "__button" in label or "quiz__" in label:
                    continue        # that argument is the class list
                if label.lower() not in known:
                    problems.append(
                        f"{path.name}: button {label!r} has no icon in "
                        f"icon.js")
    return problems


def companion_problems():
    """What the pages say about the companion PDF must match the file.

    The home page offered it twice, as "PDF, 37 pages" in one place and
    "Thirty-six pages" in another, with the file itself at 37. Nothing
    compared either claim to the PDF, so the wrong one could have stood for
    as long as anyone cared to read it.
    """
    pdf = ROOT / "claude-certifications-companion.pdf"
    if not pdf.exists():
        return ["claude-certifications-companion.pdf is missing"]
    try:
        import pymupdf
    except ImportError:
        return []          # the runner has no PDF reader; CI checks elsewhere
    with pymupdf.open(pdf) as doc:
        pages = doc.page_count
    problems = []
    # Scoped to the sentence, not the file. A file-wide search read "At 39
    # pages it is the longest of the five" on the Architect - Foundations
    # page, which is Anthropic's exam guide and nothing to do with this PDF.
    # The changelog is left alone outright: its entries record what was true
    # when each version shipped, and correcting them would be a lie about
    # the past.
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(("_site/", "site-src/", "archive/")):
            continue
        if rel == "CHANGELOG.md":
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"),
                                 1):
            if "companion" not in line.lower():
                continue
            for found in re.finditer(r"\b(\d{1,3}) pages\b", line):
                if int(found.group(1)) != pages:
                    problems.append(f"{rel}:{n}: says {found.group(0)!r}, "
                                    f"the companion has {pages}")
            for found in re.finditer(r"\b([a-z]+(?:-[a-z]+)?) pages\b",
                                      line, re.I):
                spoken = spelled_number(found.group(1))
                if spoken is not None and spoken != pages:
                    problems.append(f"{rel}:{n}: says {found.group(0)!r}, "
                                    f"the companion has {pages}")

    # The mirrored exam guides change when Anthropic revises them. The
    # Architect - Foundations page said "At 39 pages it is the longest of the
    # five" while the mirrored PDF had grown to 42, because the December
    # revision replaced the file and left the sentence behind.
    for guide in sorted(ROOT.glob("*/exam-guide.pdf")):
        slug = guide.parent.name
        with pymupdf.open(guide) as doc:
            length = doc.page_count
        page = guide.parent / "README.md"
        if not page.exists():
            continue
        for n, line in enumerate(page.read_text(encoding="utf-8").split("\n"),
                                 1):
            if "exam guide" not in line.lower():
                continue
            for found in re.finditer(r"\b(\d{1,3}) pages\b", line):
                if int(found.group(1)) != length:
                    problems.append(
                        f"{slug}/README.md:{n}: says {found.group(0)!r}, "
                        f"its exam-guide.pdf has {length}")
    return problems


def script_literal_problems():
    """No browser script may state a bank count as a literal.

    The taster on the site home read "390 questions across the five
    certifications" from a string in home.js. The bank passed 390 some time
    ago and reached 510, and nothing anywhere compared the two, because every
    count check in this repository reads markdown. The scripts are served the
    bank as JSON and can count it themselves, so a literal here is always a
    number waiting to go stale.
    """
    problems = []
    for path in sorted((ROOT / ".github" / "pages").rglob("*.js")):
        text = path.read_text(encoding="utf-8")
        # Comments explain the real exams' structure in prose and say things
        # like "70 items of which 60 are scored", which is a fact about the
        # paper and not a count of anything here. Blank them, keeping the
        # newlines so reported line numbers still point at the right line.
        text = re.sub(r"/\*.*?\*/",
                      lambda m: re.sub(r"[^\n]", " ", m.group(0)), text,
                      flags=re.S)
        for n, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith("//"):
                continue
            hit = re.search(r"\b\d{2,}\s+(?:questions|items|exams|domains)\b",
                            line)
            if hit:
                problems.append(
                    f"{path.relative_to(ROOT).as_posix()}:{n}: "
                    f"{hit.group(0)!r} is a literal; count the bank instead")
    return problems


def summary_problems():
    """The 60-second block must agree with the pages it summarizes.

    A summary is where an exam fact is most likely to go wrong and least
    likely to be noticed: it is read first, it is read by people who do not
    yet know enough to spot an error, and it is the one place in the
    repository that states a figure without the table that produced it. The
    first draft of this block said four of the five exams pass at 720 and
    Architect - Foundations passes on scenarios instead, which confuses that
    exam's structure with its pass mark, and that every one of its 60 items is
    scored, which no official guide states.

    So the block is checked against the per-exam pages rather than trusted:
    the pass line, the time limit, the fee range, and the number of exams.
    """
    problems = []
    pages = sorted(ROOT.glob("*/README.md"))
    pages = [p for p in pages
             if (p.parent / "exam-guide.pdf").exists()]
    if len(pages) != 5:
        return [f"expected 5 exam pages beside an exam-guide.pdf, found "
                f"{len(pages)}"]

    def row(page, label):
        m = re.search(rf"^\| {label} \| ([^|]+)\|", page, re.M)
        return m.group(1).strip() if m else None

    passes, times, fees = set(), set(), []
    for path in pages:
        page = path.read_text(encoding="utf-8")
        passes.add(row(page, "Passing score"))
        times.add((row(page, "Time limit") or "").split(",")[0].strip())
        # The pages write "125 USD", not "$125", so a dollar-sign pattern
        # matched nothing and this arm checked nothing at all while reporting
        # success. One page also carries "Increased from 99 USD on June 30,
        # 2026", so only the first amount on the row is this exam's fee.
        fee = row(page, "Exam fee") or row(page, "Fee") or ""
        found = re.search(r"(\d+)\s*USD", fee)
        if found:
            fees.append(int(found.group(1)))
    if len(fees) != len(pages):
        problems.append(f"read a fee from {len(fees)} of {len(pages)} exam "
                        f"pages; the Fee row has changed shape")

    for name in (".github/pages/index.md", "README.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        start = text.find("## The 60-second version")
        if start < 0:
            problems.append(f"{name}: the 60-second version is gone")
            continue
        block = text[start:text.find("\n## ", start + 10)]

        if len(passes) == 1 and passes != {None}:
            only = passes.pop()
            passes.add(only)
            number = re.search(r"(\d{3})", only)
            if number and number.group(1) not in block:
                problems.append(
                    f"{name}: every exam page says the pass mark is {only!r}, "
                    f"and the 60-second block does not say {number.group(1)}")
        elif len(passes) > 1:
            if "the same on all five" in block.lower():
                problems.append(
                    f"{name}: the block says the pass mark is the same on all "
                    f"five, but the pages give {sorted(filter(None, passes))}")

        if len(times) == 1 and times != {None}:
            only = times.pop()
            times.add(only)
            if only and only not in block:
                problems.append(
                    f"{name}: every exam page says {only!r} and the block "
                    f"does not")

        if fees:
            lo, hi = min(fees), max(fees)
            if f"${lo} to ${hi}" not in block:
                problems.append(
                    f"{name}: fees run ${lo} to ${hi} and the block does not "
                    f"say so")

        if f"{len(pages)}".isdigit() and "Five." not in block:
            problems.append(f"{name}: the block no longer says how many exams "
                            f"there are")
    return problems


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

    japanese = japanese_problems()
    if japanese:
        print(f"\n  {len(japanese)} figure(s) on the Japanese pages that do "
              f"not match:")
        for line in japanese:
            print(f"    {line}")
        return 1
    print("  the Japanese pages agree with the bank and the mock exams")

    icons = button_icon_problems()
    if icons:
        print(f"\n  {len(icons)} button(s) with no icon:")
        for line in icons:
            print(f"    {line}")
        return 1
    print("  every run-time button label has an icon")

    companion = companion_problems()
    if companion:
        print(f"\n  {len(companion)} companion claim(s) that do not match "
              f"the PDF:")
        for line in companion:
            print(f"    {line}")
        return 1
    print("  every stated companion page count matches the PDF")

    literals = script_literal_problems()
    if literals:
        print(f"\n  {len(literals)} hard-coded count(s) in browser scripts:")
        for line in literals:
            print(f"    {line}")
        return 1
    print("  no browser script states a bank count as a literal")

    summary = summary_problems()
    if summary:
        print(f"\n  {len(summary)} 60-second-block problem(s):")
        for line in summary:
            print(f"    {line}")
        return 1
    print("  the 60-second block agrees with all five exam pages")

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
