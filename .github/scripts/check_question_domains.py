"""Every question must be tagged to a domain the current exam guide publishes.

There was a guard like this once, keyed to each exam's README pie chart. It is
not in the tree any more, and its absence cost something real: the 7 December
revision rewrote the Associate Foundations blueprint, renaming five of its
seven domains and dropping one, and all eighty Associate questions kept their
November tags for two days. Nothing complained. The README pie was updated, the
guide was re-mirrored, the build stayed green, and the practice engine went on
scoring people against domains the exam no longer has.

So this reads the domain names out of the mirrored guide PDF, which is the
source of truth, rather than out of the README, which is another thing a person
has to remember to update. A tag that is not in the guide fails the build, and
the message says which exam, which question and what the guide actually lists.

    python .github/scripts/check_question_domains.py

It also reports, without failing, how far each exam's question distribution is
from its published weights. That is a content gap rather than a correctness
bug: closing it means writing questions, not renaming them, so it is surfaced
rather than enforced.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_comparison import DISPLAY, ORDER, domains  # noqa: E402

#: How far a domain's share may sit from its published weight before it is
#: worth printing. Under one question in twenty is noise, not a gap.
REPORT_AT = 2.5


def main():
    bank = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    questions = bank["questions"] if isinstance(bank, dict) else bank

    by_exam = {}
    for q in questions:
        by_exam.setdefault(q["exam"], []).append(q)

    bad = []
    for slug in ORDER:
        published = {name for _n, name, _w in domains(slug)}
        for q in by_exam.get(slug, []):
            if q["domain"] not in published:
                bad.append((slug, q.get("id", "?"), q["domain"], published))

    if bad:
        print("Questions are tagged to domains their exam guide does not list:")
        seen = set()
        for slug, qid, dom, published in bad:
            if (slug, dom) not in seen:
                seen.add((slug, dom))
                print(f"\n  {DISPLAY[slug]}: {dom!r} is not a domain of this exam")
                print(f"    the guide lists: {sorted(published)}")
            print(f"      {qid}")
        print(f"\n  {len(bad)} question(s) across {len(seen)} unknown domain(s).")
        return 1

    total = sum(len(v) for v in by_exam.values())
    print(f"  all {total} questions are tagged to a domain their exam guide lists")

    print("\n  Distribution against the published weights. These are gaps in "
          "coverage,\n  not errors, and closing them means writing questions:")
    any_gap = False
    for slug in ORDER:
        qs = by_exam.get(slug, [])
        if not qs:
            continue
        counts = Counter(q["domain"] for q in qs)
        n = len(qs)
        rows = []
        for _num, name, w in sorted(domains(slug), key=lambda d: -d[2]):
            gap = counts.get(name, 0) - w / 100 * n
            if abs(gap) >= REPORT_AT:
                rows.append(f"      {name[:46]:48} {gap:+5.1f} questions")
        if rows:
            any_gap = True
            print(f"\n    {DISPLAY[slug]} ({n} questions)")
            print("\n".join(rows))
    if not any_gap:
        print("    every domain is within "
              f"{REPORT_AT} questions of its published weight")

    # The simulator deals a paper by the published share per domain, so a
    # domain whose pool is shorter than its share cannot be dealt honestly:
    # exam.js tops the paper up from the rest of the bank to keep the length
    # right, which quietly reshapes it. That is a content gap to fill by
    # writing questions, and it fails the build rather than being reported,
    # because nothing downstream would show it.
    bank = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
    short = []
    for slug, meta in bank["exams"].items():
        blueprint = meta.get("domains") or []
        if not blueprint:
            short.append(f"{slug}: the bank publishes no blueprint")
            continue
        dealt = sum(d["onPaper"] for d in blueprint)
        if dealt != meta["items"]:
            short.append(f"{slug}: the shares total {dealt}, "
                         f"not the paper's {meta['items']} items")
        for d in blueprint:
            if d["inBank"] < d["onPaper"]:
                short.append(
                    f"{slug}: {d['name']} is {d['weight']}% of the paper, so "
                    f"{d['onPaper']} items, and the bank holds {d['inBank']}")
    if short:
        print("\n  A paper cannot be dealt to the blueprint:")
        for line in short:
            print(f"    {line}")
        return 1
    print(f"\n  all {len(bank['exams'])} exams can deal a full paper "
          "to their published blueprint")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
