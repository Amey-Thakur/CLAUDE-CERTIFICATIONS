#!/usr/bin/env python3
"""Check that every stated badge count matches the badges that actually exist.

The Claude Academy badge count appears in five places: the badge files
themselves, two galleries, and three sentences of prose. When a badge is added
by hand, at least one of those gets missed. It has been missed twice.

So the count is derived from the directory, and every other place has to agree
with it.

    python .github/scripts/check_badges.py

Exits non-zero on any disagreement.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BADGES = ROOT / "certificates" / "badges"

# The spelled forms the prose may use. The list has to run ahead of the badge
# count: when the twenty-seventh badge arrived, spelled(27) returned None and
# every page that correctly said "twenty-seven badges" was reported as
# disagreeing with the twenty-seven badges on disk.
_ONES = ("zero", "one", "two", "three", "four", "five", "six", "seven",
         "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
         "fifteen", "sixteen", "seventeen", "eighteen", "nineteen")
_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
         "eighty", "ninety")


def spelled(n):
    """The English word for a count, generated rather than tabulated.

    This was a hand-written table that stopped at thirty-two. A table like
    that fails in the worst direction: once the count passes its last entry,
    spelled() returns None and every page that states the number *correctly*
    is reported as disagreeing. It had already happened once, at twenty-seven.
    """
    if not 0 <= n < 100:
        return None
    if n < 20:
        return _ONES[n]
    tens, ones = divmod(n, 10)
    return _TENS[tens] + (f"-{_ONES[ones]}" if ones else "")


def main():
    files = sorted(p.stem for p in BADGES.glob("*.png"))
    n = len(files)
    problems = []
    print(f"  {n} badge images in {BADGES.relative_to(ROOT).as_posix()}")

    # Every badge file must be shown in both galleries, and both galleries must
    # show only badges that exist.
    galleries = {
        "README.md": re.compile(r'certificates/badges/([\w-]+)\.png'),
        "certificates/README.md": re.compile(r'(?<!certificates/)badges/([\w-]+)\.png'),
    }
    for rel, pattern in galleries.items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        shown = sorted(set(pattern.findall(text)))
        missing = [f for f in files if f not in shown]
        extra = [s for s in shown if s not in files]
        print(f"  {rel}: {len(shown)} badges shown")
        if missing:
            problems.append(f"{rel} does not show: {', '.join(missing)}")
        if extra:
            problems.append(f"{rel} shows badges with no image: {', '.join(extra)}")

    # The prose counts, each of which has drifted at least once.
    #
    # What is counted is the number of badges, which since 3 September 2026 is
    # not the number of courses that have one: AI Fluency for Creative Work
    # issued twice, so twenty-four courses hold twenty-five badges. Both
    # numbers appear in these sentences and the earlier patterns, written when
    # they were the same number, read whichever came first. So the phrase
    # looked for is the count standing immediately before the word "badges".
    word = spelled(n)
    # A bold number, a plain number, or a spelled word, standing immediately
    # before "badges". The plain-number case was missing, so a sentence like
    # "All 22 certificates and 28 badges" was never examined at all.
    COUNT = re.compile(r"(\*\*\d+\*\*|\d+|[A-Za-z]+(?:-[A-Za-z]+)?)\s+badges\b")
    # A token only claims a count if it is a number. A blocklist of the
    # other words ("the", "these", "Credly", "Academy") would need extending
    # every time the prose gained a phrase, and the first thing it missed
    # would be reported as a wrong count.
    NUMBER_WORDS = {spelled(i) for i in range(100)} - {None}
    for rel in ("README.md", "certificates/README.md", ".github/pages/index.md",
                ".github/pages/certificates-header.md"):
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"{rel}: missing, so its badge count cannot be checked")
            continue
        text = path.read_text(encoding="utf-8")
        found = []
        for m in COUNT.finditer(text):
            token = m.group(1).strip("*")
            if not (token.isdigit() or token.lower() in NUMBER_WORDS):
                continue
            # One heading in these files counts the badges held by a single
            # course rather than the gallery: "Two badges, one course", about
            # AI Fluency for Creative Work being issued twice. That is a
            # different and correct claim, so it is excluded by the exact
            # phrase that follows it.
            #
            # The window has to be this tight. A loose "is 'one course'
            # nearby" test also swallowed "twenty-eight badges in all because
            # one course issued two", which is a total claim and the only one
            # on that page, leaving the page unchecked.
            if text[m.end():].startswith(", one course"):
                continue
            found.append(token)
        wanted = {str(n), word or str(n)}
        if not found:
            problems.append(f"{rel}: no sentence states how many badges there are")
            continue
        # Every stated count has to agree, not just one of them. This used to
        # pass a page as soon as any single sentence was right, which is the
        # one failure mode the check exists to catch.
        disagreeing = [f for f in dict.fromkeys(found) if f.lower() not in wanted]
        shown = ", ".join(f"'{f}'" for f in dict.fromkeys(found))
        print(f"  {rel}: prose says {shown}"
              f"{'' if not disagreeing else f' (expected {n} or {word})'}")
        for f in disagreeing:
            problems.append(f"{rel} says '{f}' badges, but there are {n}")

    for p in problems:
        print(f"  FAIL  {p}")
    if problems:
        print(f"\n  {len(problems)} disagreement(s).")
        return 1
    print(f"\n  all badge counts agree on {n}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
