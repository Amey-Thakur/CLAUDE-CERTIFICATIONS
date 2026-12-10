"""The repository is written in American English. This is the guard.

It was an inline heredoc inside checks.yml, which meant it could only ever run
on the runner. That is not a small inconvenience: a guard you cannot run before
pushing is one you find out about from a red build, which is how four British
spellings reached the artwork of a published GIF. The same code lives here now
and the workflow calls it, so the check that runs in CI is the check you can
run locally.

    python .github/scripts/check_spelling.py

It then went on passing while twenty British spellings sat in the published
question banks, because a list of nineteen stems only catches the nineteen
words someone thought of. "summarise" was in five questions, "anonymised" in
three, and "authorisation" in three, none of them on the list.

So there are two rules now. The stem list still catches the words that have
nothing in common with each other, such as behaviour and centre. The family
rule catches the whole -ise group at once, which is the group that actually
recurs, by matching every -ise, -ised, -ising, -iser and -isation form and
then subtracting the words American English spells that way.

That subtraction is the part to maintain. American English keeps the s in
advertise, comprise, exercise, supervise, surprise and a few dozen more, and
a word missing from AMERICAN below will be reported as British when it is
not. The failure is loud and the fix is one line, which is the right way
round: the alternative is a guard that stays quiet.

This file names the forms it forbids, so it skips itself, as the workflow did.
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent

#: Stems, not whole words, so "organise", "organised" and "organisation" are
#: all caught by one entry. For British forms outside the -ise family.
WORDS = ("behaviour organis catalogue licence utilis recognis memoris programme "
         "artefact "
         "labelled centre practise prioritis colour whilst amongst modelling "
         "customis defence offence").split()

STEMS = re.compile(r"\b\w*(" + "|".join(WORDS) + r")\w*\b", re.I)

#: Every -ise form, before the American ones are subtracted.
FAMILY = re.compile(r"\b[A-Za-z]{3,}?is(?:ations?|e|ed|es|ing|ers?)\b")

#: Every -our form, likewise. The stem list above happened to name behaviour
#: and colour, which hid the fact that the rest of the family, honour, favour,
#: rigour, endeavour and a dozen more, had nothing watching it at all.
FAMILY_OUR = re.compile(r"\b[A-Za-z]{2,}our(?:s|ed|ing|able|ably)?\b")

#: The -yse verbs, which neither rule above can see: the stem list never named
#: one, and "analyse" contains no "is" for the -ise family to match. Found
#: analyse in a slash command and artefact in three pieces of published study
#: content, all of which had gone unwatched since the repository began.
#: "analyses" is deliberately absent, because it is also the correct American
#: plural of "analysis"; a guard that reports a right spelling as wrong is
#: worse than no guard at all. Geyser is the one American word the shape hits.
FAMILY_YSE = re.compile(r"\b(?!geysers?\b)[A-Za-z]{2,}ys(?:e|ed|ing|ers?)\b")

#: Words American English spells with an s. Extend this when a real word is
#: reported; do not loosen FAMILY.
AMERICAN = frozenset("""
advertise advertised advertisement advertisements advertiser advertisers
advertises advertising advise advised adviser advisers advises advising
appraise appraised appraiser appraises appraising arise arisen arises arising
braise braised bruise bruised bruises chastise chastised chastises
circumcise circumcised comprise comprised comprises comprising compromise
compromised compromises compromising concise cruise cruised cruiser cruisers
cruises demise despise despised despises devise devised devises devising
disguise disguised disguises enterprise enterprises excise excised exercise
exercised exerciser exercises exercising expertise franchise franchised
franchises guise guises improvise improvised improvises improvising incise
incised merchandise noise noises overpromise overpromised overpromises
overpromising paradise poise poised praise praised praises praising precise
premise premises prise prised promise promised promises promising raise
raised raiser raises raising revise revised revises revising rise risen
rises riser risers supervise supervised supervises supervising unsupervised surmise
surmised surprise surprised surprises surprising televise televised
treatise treatises underpromise underpromising wise wiser wises
amour amours contour contoured contouring contours detour detoured detours
dour devour devoured devouring devours flour floured flours four fours
glamour hour hours our paramour paramours pour poured pouring pours
sour soured souring sours troubadour troubadours velour your
""".split())


def american(word):
    """True when this -ise or -our form is correct American English."""
    low = word.lower()
    if low in AMERICAN:
        return True
    # -wise is a suffix, not the British -ise: likewise, stepwise, pairwise.
    if low.endswith("wise"):
        return True
    # An interior capital means a code identifier, not prose: isRevised,
    # parseIsoDate. Those are names, and renaming them is not a spelling fix.
    if re.search(r"[a-z][A-Z]", word):
        return True
    return False


KEEP = (".md", ".py", ".tsv", ".yml", ".css", ".js")
SKIP = ("/.git/", "site-src/", "_site/", "__pycache__",
        ".github/workflows/", "check_spelling.py")


def main():
    found = []
    files = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in KEEP:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if any(s in "/" + rel for s in SKIP):
            continue
        files += 1
        for n, line in enumerate(
                path.read_text(encoding="utf-8", errors="replace")
                    .splitlines(), 1):
            # A word such as "prioritises" matches both rules. Report the
            # place once: two lines for one word reads like two problems.
            seen = set()
            for m in list(STEMS.finditer(line)) + [
                    m for rx in (FAMILY, FAMILY_OUR, FAMILY_YSE)
                    for m in rx.finditer(line)
                    if not american(m.group(0))]:
                at = (m.start(), m.group(0))
                if at not in seen:
                    seen.add(at)
                    found.append(f"{rel}:{n}: {m.group(0)}")

    if found:
        print("This repository is written in American English. Found:")
        print("\n".join(f"  {f}" for f in found[:60]))
        if len(found) > 60:
            print(f"  ... and {len(found) - 60} more")
        print("\n  A word here that is genuinely American belongs in "
              "AMERICAN in this script.")
        return 1
    print(f"  spelling is uniform: {len(WORDS)} watched stems and the whole "
          f"-ise, -our and -yse families, across {files} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
