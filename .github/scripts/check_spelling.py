"""The repository is written in American English. This is the guard.

It was an inline heredoc inside checks.yml, which meant it could only ever run
on the runner. That is not a small inconvenience: a guard you cannot run before
pushing is one you find out about from a red build, which is how four British
spellings reached the artwork of a published GIF. The same code lives here now
and the workflow calls it, so the check that runs in CI is the check you can
run locally.

    python .github/scripts/check_spelling.py

This file names the forms it forbids, so it skips itself, as the workflow did.
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent

#: Stems, not whole words, so "organise", "organised" and "organisation" are
#: all caught by one entry.
WORDS = ("behaviour organis catalogue licence utilis recognis memoris programme "
         "labelled centre practise prioritis colour whilst amongst modelling "
         "customis defence offence").split()

PATTERN = re.compile(r"\b\w*(" + "|".join(WORDS) + r")\w*\b", re.I)
KEEP = (".md", ".py", ".tsv", ".yml", ".css", ".js")
SKIP = ("/.git/", "site-src/", "_site/", "__pycache__",
        ".github/workflows/", "check_spelling.py")


def main():
    found = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in KEEP:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if any(s in "/" + rel for s in SKIP):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        found += [f"{rel}: {m.group(0)}" for m in PATTERN.finditer(text)]
    if found:
        print("This repository is written in American English. Found:")
        print("\n".join(f"  {f}" for f in found[:40]))
        if len(found) > 40:
            print(f"  ... and {len(found) - 40} more")
        return 1
    print(f"  spelling is uniform across {len(WORDS)} watched forms")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
