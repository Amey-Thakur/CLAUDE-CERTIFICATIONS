"""Every generated picture must be branded and sourced the same way.

The artwork in this repository is built by three programs, and until now
nothing checked that they agreed. They did not. The two flashcards used the
footer's sourcing slot for a UI label, so they were the only cards that never
said where their facts came from, and the four GIFs passed no note at all, so
they showed the Anthropic wordmark over empty space. Both were invisible
unless you lined the pictures up side by side, which is exactly the kind of
drift a guard should catch instead of a person.

What is checked, for every SVG the generators write:

  the credit line   the author's name and the repository, so a card that is
                    reposted on its own still says where it came from
  the wordmark      drawn as a path, so there is no font to go missing
  one sourcing line and only one, naming who published the facts on that card

The sourcing line is checked against a list rather than merely for existence,
because the failure this is really guarding against is a near-miss: a second
wording of the same sentence that reads fine alone and looks wrong beside its
neighbour. Add a genuinely new wording to NOTES below when a card needs one.

The GIFs are not checked here. They are not written as SVG, and their frames
are already fingerprinted by build_gifs.py --check, which covers the footer
along with everything else that reaches a pixel.

    python .github/scripts/check_branding.py
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ASSETS = Path(__file__).resolve().parent.parent / "assets"

#: Every sourcing line any card is allowed to carry. One per publisher of
#: facts, not one per card, so cards that draw on the same source read alike.
NOTES = {
    "Facts drawn from the official Anthropic exam guides",
    "Facts drawn from the official Anthropic exam guide",
    "Facts drawn from the official Anthropic exam guides and policies",
    "Scenarios published in the official Anthropic exam guide",
    "Requirements published by Anthropic and Pearson VUE",
    "Confidentiality terms published by Anthropic",
    "Course catalog published on Claude Academy",
    "Method from the official preparation guidance",
    "A sample, not a result or a credential. "
    "Exam facts from the official Anthropic exam guides",
}

#: A path lifted straight from the logo file, so the check follows the logo
#: rather than a copy of it that could drift.
def _wordmark_path():
    svg = (ASSETS / "logos" / "anthropic-wordmark.svg").read_text(encoding="utf-8")
    paths = re.findall(r'<path[^>]*d="([^"]+)"', svg)
    assert paths, "the wordmark logo has no paths to match on"
    return max(paths, key=len)


WORDMARK_PATH = _wordmark_path()

AUTHOR = "Amey Thakur"
REPO = "github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"

# The footer note is the end-anchored 12px line in the footer band.
NOTE_RE = re.compile(r'font-size="12" fill="#[0-9a-fA-F]{3,6}" '
                     r'text-anchor="end">([^<]*)</text>')


def main():
    svgs = sorted(ASSETS.glob("*.svg"))
    if not svgs:
        print("  FAIL  no generated SVGs found; did the build run?")
        return 1

    problems = []
    for svg in svgs:
        t = svg.read_text(encoding="utf-8")
        where = svg.name

        if AUTHOR not in t or REPO not in t:
            problems.append(f"{where}: no credit line")
        # The wordmark is drawn as paths lifted from the logo file, so the
        # test is whether one of those exact paths is present. Searching for
        # the word "Anthropic" instead looks like it works and does not: it
        # matches the sourcing line, so two cards whose source is Claude
        # Academy rather than Anthropic reported a missing wordmark they
        # both in fact had.
        if WORDMARK_PATH not in t:
            problems.append(f"{where}: no Anthropic wordmark")

        notes = [n.strip() for n in NOTE_RE.findall(t) if n.strip()]
        if not notes:
            problems.append(f"{where}: no sourcing line under the wordmark")
        elif len(notes) > 1:
            problems.append(f"{where}: {len(notes)} lines under the wordmark, "
                            f"which is the crowding the one-line footer avoids: "
                            f"{notes}")
        elif notes[0] not in NOTES:
            problems.append(f"{where}: sourcing line is not one of the agreed "
                            f"wordings: {notes[0]!r}")

    if problems:
        for p in problems:
            print(f"  FAIL  {p}")
        print(f"\n  {len(problems)} branding problem(s) across {len(svgs)} cards.")
        return 1

    print(f"  all {len(svgs)} generated cards carry the credit line, the "
          f"wordmark and one agreed sourcing line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
