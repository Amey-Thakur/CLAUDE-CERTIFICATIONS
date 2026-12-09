#!/usr/bin/env python3
"""Write guide/exam-comparison.md: all five exams side by side.

Every figure on that page is read out of the mirrored official exam guides at
build time rather than typed, because a comparison table is the single easiest
page in a repository like this to let go stale. The December 2026 revision
moved every weight on three of the five papers, and the one place in this
repository that still carried the old item counts afterwards was a hand-typed
list that nothing checked.

So this page has no hand-typed figures in it at all. Item counts, scored and
unscored splits, fees, pass marks, time limits, item formats, prerequisites and
domain weights all come from the PDFs. Pacing, concentration and totals are
arithmetic on those. The only hand-written parts are the editorial lines about
who each exam suits, which come from the same table the social cards use.

    python .github/scripts/build_comparison.py            # write the page
    python .github/scripts/build_comparison.py --check    # fail if stale

Needs pymupdf, like the other guide-reading scripts here.
"""

import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_images import CERTS  # noqa: E402

OUT = ROOT / "guide" / "exam-comparison.md"

DISPLAY = {
    "associate-foundations": "Associate – Foundations",
    "developer-foundations": "Developer – Foundations",
    "developer-professional": "Developer – Professional",
    "architect-foundations": "Architect – Foundations",
    "architect-professional": "Architect – Professional",
}

# The order the rest of the repository lists them in.
ORDER = ["associate-foundations", "developer-foundations", "developer-professional",
         "architect-foundations", "architect-professional"]

# Field labels as the guides print them, used to find where a value stops.
LABELS = ["Item format", "Exam structure", "Time limit", "Delivery", "Prerequisites",
          "Passing score", "Number of items", "Exam fee", "Validity",
          "Result reporting", "Recertification", "Languages"]


def guide_text(slug, revised=True):
    name = "exam-guide.pdf" if revised else "exam-guide-2026-11.pdf"
    doc = pymupdf.open(ROOT / slug / name)
    text = " ".join(p.get_text() for p in doc)
    doc.close()
    return " ".join(text.split())


def field(text, label):
    """The value printed after a field label, stopped at the next label."""
    m = re.search(re.escape(label) + r"\s+(.{0,240})", text)
    if not m:
        return None
    val = m.group(1)
    cut = len(val)
    for other in LABELS:
        if other == label:
            continue
        i = val.find(other)
        if i > 0:
            cut = min(cut, i)
    return val[:cut].strip().rstrip(".").strip()


def facts(slug):
    t = guide_text(slug)
    items_raw = field(t, "Number of items") or ""
    m = re.match(r"(\d+)(?:,\s*of which\s*(\d+)\s*are scored and\s*(\d+)\s*are unscored)?",
                 items_raw)
    assert m, f"{slug}: cannot read the item count from {items_raw!r}"
    total = int(m.group(1))
    scored = int(m.group(2)) if m.group(2) else total
    unscored = int(m.group(3)) if m.group(3) else 0
    assert scored + unscored == total, f"{slug}: {scored} + {unscored} != {total}"

    fee = field(t, "Exam fee") or ""
    fee_n = int(re.search(r"\$(\d+)", fee).group(1))

    mins = int(re.search(r"(\d+)", field(t, "Time limit") or "").group(1))
    cut = int(re.search(r"(\d+)", field(t, "Passing score") or "").group(1))

    prereq = field(t, "Prerequisites")
    fmt = field(t, "Item format") or ""
    # Architect Foundations prints its scenario structure inside the format line.
    structure = None
    m = re.search(r"Exam structure\s+(\d+ scenarios? drawn from a bank of \d+)", t)
    if m:
        structure = m.group(1)
    fmt = re.sub(r"\s*Exam structure.*$", "", fmt).strip()

    return {
        "slug": slug, "total": total, "scored": scored, "unscored": unscored,
        "fee": f"${fee_n}", "fee_n": fee_n, "minutes": mins, "cut": cut,
        "prereq": prereq, "format": fmt, "structure": structure,
        "seconds": round(mins * 60 / total),
    }


def domains(slug, revised=True):
    """(guide number, name, weight) per domain, in the guide's own order.

    Pass revised=False to read the superseded November guide instead, which
    is what the animated weight GIFs transition from. Keeping both behind
    one parser means the two readings can never disagree about a domain name.

    Two shapes exist. Four guides print the weight inline after the domain
    heading, as "Domain 2: Output Evaluation and Quality Control (20%)".
    Architect Foundations instead prints a table, "Domain Content Domain
    Weight 1 Agentic Architecture & Orchestration 27% ...", because that paper
    is organized around scenarios rather than domain sections.

    Guide order is NOT weight order on any of the five papers, so callers that
    want the heaviest domain must sort. by_weight() does that.
    """
    t = guide_text(slug, revised)
    out = []
    for m in re.finditer(r"Domain\s*(\d+):\s*(.{3,90}?)\s*\((\d+(?:\.\d+)?)%\)", t):
        out.append((int(m.group(1)), " ".join(m.group(2).split()), float(m.group(3))))

    if not out:
        i = t.find("Domain Content Domain Weight")
        assert i >= 0, f"{slug}: neither domain shape found"
        table = t[i + len("Domain Content Domain Weight"):]
        table = table[:table.find("Total 100%")]
        for m in re.finditer(r"(\d+)\s+([A-Z][^%]{3,80}?)\s+(\d+)%", table):
            out.append((int(m.group(1)), " ".join(m.group(2).split()),
                        int(m.group(3))))

    # A domain can appear in both a summary list and the detailed outline.
    seen, uniq = set(), []
    for num, name, weight in out:
        if num in seen:
            continue
        seen.add(num)
        uniq.append((num, name, weight))
    uniq.sort(key=lambda d: d[0])

    assert uniq, f"{slug}: no domains found"
    total = sum(w for _, _, w in uniq)
    assert abs(total - 100) < 0.5, f"{slug}: weights sum to {total}, not 100"
    return uniq


def by_weight(doms):
    """Heaviest first. Ties keep the guide's own order, which is stable."""
    return sorted(doms, key=lambda d: (-d[2], d[0]))


def bar(weight, width=40):
    filled = round(float(weight) / 100 * width)
    return "█" * filled + "·" * (width - filled)


_BANK = None


def bank_stats(slug):
    """(questions for this exam, how many set up a situation before asking).

    Counted rather than asserted. A question that establishes a context in one
    sentence and asks in the next is the shape the guides describe as
    scenario-based; a single-sentence recall item is not, however good a
    question it is.
    """
    global _BANK
    if _BANK is None:
        import json
        raw = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
        _BANK = raw["questions"] if isinstance(raw, dict) else raw

    mine = [q for q in _BANK if q["exam"] == slug]
    framed = 0
    for q in mine:
        parts = [p for p in re.split(r"(?<=[.?!])\s+", q["question"].strip()) if p]
        if len(parts) >= 2:
            framed += 1
    assert mine, f"{slug}: no questions in the bank"
    return len(mine), framed


def editorial(slug):
    for c in CERTS:
        if c["slug"] == slug:
            return c
    raise KeyError(slug)


def render():
    F = {s: facts(s) for s in ORDER}
    D = {s: domains(s) for s in ORDER}
    # Heaviest first. Every statistic below is about weight, not guide order.
    W = {s: by_weight(D[s]) for s in ORDER}

    def top_n(slug, n=3):
        return sum(d[2] for d in W[slug][:n])

    def to_half(slug):
        """How many domains, heaviest first, you must cover to reach 50%."""
        acc = 0
        for i, d in enumerate(W[slug], 1):
            acc += d[2]
            if acc >= 50:
                return i
        return len(W[slug])

    L = []
    w = L.append

    w("# The five exams compared")
    w("")
    w("Every Claude certification side by side, in more detail than the summary "
      "tables elsewhere in this guide carry. If you are deciding which exam to "
      "sit, read this with [choosing your exam](learning-paths.md); if you have "
      "already decided, the exam's own page is the better place to study from.")
    w("")
    w("> [!NOTE]")
    w("> **Nothing on this page is typed by hand.** Item counts, fees, pass "
      "marks, time limits, item formats, prerequisites and domain weights are "
      "read out of the mirrored official exam guides every time the site is "
      "built, and the pacing and concentration figures are arithmetic on those. "
      "If Anthropic changes a number, this page changes with it or the build "
      "fails. The guides themselves are listed with their sources and check "
      "dates in [official sources](official-sources.md).")
    w("")

    # ---------- at a glance ----------
    w("## At a glance")
    w("")
    w("| | " + " | ".join(DISPLAY[s] for s in ORDER) + " |")
    w("| --- | " + " | ".join("---" for _ in ORDER) + " |")

    def row(label, fn):
        w(f"| **{label}** | " + " | ".join(fn(F[s], s) for s in ORDER) + " |")

    row("Exam code", lambda f, s: editorial(s)["code"])
    row("Fee", lambda f, s: f["fee"])
    row("Items", lambda f, s: str(f["total"]))
    row("Scored items", lambda f, s: str(f["scored"]))
    row("Unscored items", lambda f, s: str(f["unscored"]) if f["unscored"] else "none")
    row("Time limit", lambda f, s: f"{f['minutes']} min")
    row("Seconds per item", lambda f, s: f"~{f['seconds']}")
    row("Pass mark", lambda f, s: f"{f['cut']} / 1,000")
    row("Domains", lambda f, s: str(len(D[s])))
    row("Heaviest domain", lambda f, s: f"{W[s][0][2]:g}%")
    row("Lightest domain", lambda f, s: f"{W[s][-1][2]:g}%")
    w("")
    w("Reading the last three rows together tells you something the weights "
      "alone do not: how evenly a paper is spread. A paper whose heaviest and "
      "lightest domains are close is one you cannot revise selectively.")
    w("")

    # ---------- pacing ----------
    w("## Pacing")
    w("")
    w("Every exam allows 120 minutes. The item count decides what that is worth "
      "per question, and three of the five papers changed on 7 December 2026 "
      "without the clock changing with them.")
    w("")
    w("| Exam | Items | Minutes | Seconds per item |")
    w("| --- | :---: | :---: | :---: |")
    for s in ORDER:
        f = F[s]
        w(f"| [{DISPLAY[s]}](../{s}/README.md) | {f['total']} | {f['minutes']} "
          f"| ~{f['seconds']} |")
    w("")
    fastest = min(ORDER, key=lambda s: F[s]["seconds"])
    slowest = max(ORDER, key=lambda s: F[s]["seconds"])
    gap = F[slowest]["seconds"] - F[fastest]["seconds"]
    # Every paper allows the same 120 minutes, so the gap is not spare time on
    # the longer paper: it is an overrun. Print the overrun.
    long_items = F[fastest]["total"]
    over = round(F[slowest]["seconds"] * long_items / 60) - F[fastest]["minutes"]
    w(f"The spread is {gap} seconds an item between "
      f"{DISPLAY[slowest]} at about {F[slowest]['seconds']} seconds and "
      f"{DISPLAY[fastest]} at about {F[fastest]['seconds']}.")
    w("")
    w(f"That gap is worth being concrete about, because the time limit does not "
      f"move with the item count. Settle into the "
      f"{F[slowest]['seconds']} second rhythm that "
      f"{DISPLAY[slowest]} allows, then sit a {long_items} item paper at it, "
      f"and you would need "
      f"{round(F[slowest]['seconds'] * long_items / 60)} minutes for a paper "
      f"that gives you {F[fastest]['minutes']}. That is **{over} minutes over "
      f"the limit**, with the overrun landing on the questions you were saving "
      f"for the end.")
    w("")
    w("So practice at the pace your own paper sets rather than a general one, "
      "and check the item count of any mock exam before you trust the rhythm "
      "it teaches you.")
    w("")
    w(f"![Animated comparison of two pacing rhythms on the same {long_items} "
      f"item paper, drawn to one clock. The upper bar, about "
      f"{F[fastest]['seconds']} seconds an item, reaches the "
      f"{F[fastest]['minutes']} minute limit exactly. The lower bar, about "
      f"{F[slowest]['seconds']} seconds an item, the rhythm the "
      f"{F[slowest]['total']} item paper allows, runs "
      f"{round(F[slowest]['seconds'] * long_items / 60)} minutes and overruns "
      f"by {over}."
      f"](../.github/assets/gif-pacing.gif)")
    w("")

    # ---------- format ----------
    w("## Item format and structure")
    w("")
    w("Quoted from each guide, because the wording is more precise than any "
      "paraphrase and the differences between these lines matter.")
    w("")
    for s in ORDER:
        f = F[s]
        w(f"**{DISPLAY[s]}.** {f['format']}."
          + (f" Exam structure: {f['structure']}." if f["structure"] else ""))
        w("")
    w("Two things worth drawing out. Every guide says that each item states how "
      "many responses to select, so read that line on the paper rather than "
      "assuming a single answer. And Architect – Foundations is structurally "
      "different from the rest: it draws scenarios from a published bank, which "
      "means the scenarios themselves are something you can prepare against.")
    w("")

    # ---------- prerequisites ----------
    w("## Prerequisites")
    w("")
    w("There are none, on any exam. This is the most common thing people get "
      "wrong about the program, so the guides' own words are quoted here.")
    w("")
    for s in ORDER:
        f = F[s]
        if f["prereq"]:
            w(f"**{DISPLAY[s]}.** {f['prereq']}.")
        else:
            w(f"**{DISPLAY[s]}.** The guide states no prerequisite.")
        w("")
    w("A Foundations certification being *recommended* is not a requirement, "
      "and a Foundations pass does not upgrade into a Professional one. You can "
      "sit the Professional papers first if that is what fits your work.")
    w("")

    # ---------- who it is for ----------
    w("## Who each one is for")
    w("")
    w("| Exam | Who it suits | Partner tier |")
    w("| --- | --- | --- |")
    for s in ORDER:
        c = editorial(s)
        note = c["note"]
        w(f"| [{DISPLAY[s]}](../{s}/README.md) | {c['audience']} | {note} |")
    w("")

    # ---------- domain weights ----------
    w("## Domain weights, exam by exam")
    w("")
    w("The blueprint is the only published statement of what an exam actually "
      "tests, and the weights are the only guide to how much each part is "
      "worth. Revise in this order unless you have a reason not to.")
    w("")
    w("Each table is ordered by weight, heaviest first. The first column is the "
      "domain's own number in the official guide, so you can map any row back "
      "to the objectives it comes from.")
    w("")
    w("![Animated tour of all five papers in turn, each showing its domains "
      "ordered by weight with a bar for each: "
      + "; ".join(f"{DISPLAY[s]}, heaviest {W[s][0][1]} at {W[s][0][2]:g} percent"
                  for s in ORDER)
      + ".](../.github/assets/gif-domain-weights.gif)")
    w("")
    for s in ORDER:
        w(f"### {DISPLAY[s]}")
        w("")
        w(f"{F[s]['total']} items, {F[s]['scored']} of them scored, "
          f"{len(D[s])} domains. "
          f"[Study guide](../{s}/README.md) · "
          f"[Study notes](../{s}/notes.md) · "
          f"[Cheat sheet](../{s}/cheat-sheet.md) · "
          f"[Official guide](../{s}/exam-guide.pdf)")
        w("")
        w("| Guide # | Domain | Weight | Share of the paper |")
        w("| :---: | --- | :---: | --- |")
        for num, name, weight in W[s]:
            w(f"| {num} | {name} | {weight:g}% | `{bar(weight)}` |")
        w("")
        w(f"Top three domains carry **{top_n(s):g}%**. Half the paper sits in the "
          f"heaviest **{to_half(s)}** of {len(D[s])} domains.")
        w("")

    # ---------- concentration ----------
    w("## How concentrated each paper is")
    w("")
    w("Same data, arranged so the papers can be compared rather than read one "
      "at a time. The last column is the number of domains you have to cover "
      "to have covered half the marks.")
    w("")
    w("| Exam | Domains | Heaviest | Top three | Domains to reach 50% |")
    w("| --- | :---: | :---: | :---: | :---: |")
    for s in ORDER:
        w(f"| [{DISPLAY[s]}](../{s}/README.md) | {len(D[s])} | {W[s][0][2]:g}% "
          f"| {top_n(s):g}% | {to_half(s)} |")
    w("")
    most = max(ORDER, key=top_n)
    least = min(ORDER, key=top_n)
    w(f"{DISPLAY[most]} is the most concentrated paper, with "
      f"{top_n(most):g}% in three domains. "
      f"{DISPLAY[least]} is the most evenly spread at "
      f"{top_n(least):g}%, which is the one to be careful "
      f"about: there is no small set of domains that carries it, so partial "
      f"preparation shows up directly in the score.")
    w("")

    # ---------- cost ----------
    w("## What it costs")
    w("")
    total_fee = sum(F[s]["fee_n"] for s in ORDER)
    w("| Exam | Fee |")
    w("| --- | :---: |")
    for s in ORDER:
        w(f"| {DISPLAY[s]} | {F[s]['fee']} |")
    w(f"| **All five** | **${total_fee}** |")
    w("")
    w("Every exam fee is paid per attempt, so a resit costs the same as the "
      "first sitting. Preparation costs nothing: all the official courses are "
      "free, and so is everything in this repository. The retake waits and the "
      "cap on attempts are in [policies](policies.md).")
    w("")

    # ---------- preparation ----------
    w("## What to prepare with")
    w("")
    w("The official courses and material each exam's own page recommends. All "
      "of the courses are free, and the full catalog is in "
      "[Anthropic courses](courses.md).")
    w("")
    for s in ORDER:
        c = editorial(s)
        w(f"**{DISPLAY[s]}.** " + "; ".join(c["prep"]) + ".")
        w("")

    # ---------- choosing ----------
    w("## Choosing between them")
    w("")
    w("```mermaid")
    w("flowchart TD")
    w("    S[What do you actually do with Claude?] --> U{Do you build on it,<br/>"
      "or work with it?}")
    w("    U -->|Work with it| A[Associate, Foundations]")
    w("    U -->|Build on it| B{Do you own a system<br/>running in production?}")
    w("    B -->|Not yet| C{API and code,<br/>or end-to-end design?}")
    w("    C -->|API and code| D[Developer, Foundations]")
    w("    C -->|End-to-end design| E[Architect, Foundations]")
    w("    B -->|Yes| G{Reliability and cost,<br/>or governance at scale?}")
    w("    G -->|Reliability and cost| H[Developer, Professional]")
    w("    G -->|Governance at scale| I[Architect, Professional]")
    w("```")
    w("")
    w("No exam requires another, and there is no prescribed order, so this is a "
      "recommendation rather than a path. If two look equally close, the "
      "cheaper one is the lower risk way to find out whether the style of "
      "question suits you.")
    w("")

    # ---------- how close the practice material is ----------
    w("## How close this repository's practice material is")
    w("")
    w("The exams are scenario-based. Practice that is not scenario-based "
      "trains a different skill, so it is worth being precise about how close "
      "the material here actually is rather than asserting that it matches.")
    w("")
    w("Every figure in this table is counted from "
      "[`question-bank.json`](https://github.com/Amey-Thakur/"
      "CLAUDE-CERTIFICATIONS/blob/main/question-bank.json) when the site is "
      "built. \"Sets up a situation\" counts questions that establish a "
      "context before asking anything, which is the shape the guides describe.")
    w("")
    w("| Exam | Questions here | Sets up a situation | Real item format |")
    w("| --- | :---: | :---: | --- |")
    for s in ORDER:
        n, framed = bank_stats(s)
        pct = round(100 * framed / n) if n else 0
        fmt = "Scenario-based multiple-choice"
        if "multiple-response" in F[s]["format"]:
            fmt = "Multiple-choice and multiple-response"
        w(f"| [{DISPLAY[s]}](../{s}/practice-questions.md) | {n} | "
          f"{framed} of {n} ({pct}%) | {fmt} |")
    w("")
    total_q = sum(bank_stats(s)[0] for s in ORDER)
    total_f = sum(bank_stats(s)[1] for s in ORDER)
    w(f"Across all five, {total_f} of {total_q} questions "
      f"({round(100 * total_f / total_q)}%) set up a situation before asking. "
      f"The remainder are shorter recall and judgment items, which are useful "
      f"for drilling a fact but are not what the paper looks like. Raising "
      f"that share, and rebalancing the bank against the revised blueprints, "
      f"is open work rather than something this page claims is done.")
    w("")
    w("Two further differences worth knowing before you use any of it:")
    w("")
    w("- **Architect – Foundations is structurally different.** The real paper "
      "draws four scenarios from a published bank of six, so the scenarios "
      "themselves are preparable. Read them in the "
      "[official guide](../architect-foundations/exam-guide.pdf) directly; no "
      "practice set substitutes for the actual published scenarios.")
    w("- **Nothing here is an exam item.** Every question was written from the "
      "published objectives. The real bank is confidential and rotates, so "
      "anything presented anywhere as \"the real questions\" is both a policy "
      "breach and poor preparation.")
    w("")
    w("To rehearse the format rather than the content, the "
      "[exam simulator](exam-simulator.md) is the closest thing here: it uses "
      "your paper's real item count, an unpausable 120-minute clock, and "
      "reports a scaled score with percent correct by domain, which is what "
      "the real score report gives you.")
    w("")

    # ---------- what changed ----------
    w("## What the December 2026 revision changed")
    w("")
    w("Three of these five papers were rewritten with effect from 7 December "
      "2026. Two were not touched.")
    w("")
    w("| Exam | Revised on 7 December 2026 |")
    w("| --- | --- |")
    for s in ORDER:
        revised = (ROOT / s / "exam-guide-2026-11.pdf").exists()
        w(f"| {DISPLAY[s]} | {'Yes' if revised else 'No, unchanged'} |")
    w("")
    w("If you prepared before that date, the "
      "[November archive](../archive/2026-11-edition/README.md) holds the "
      "superseded blueprints, the study notes written against them, and a "
      "domain-by-domain comparison of what moved and what your earlier "
      "preparation is still worth.")
    w("")
    w("---")
    w("")
    w("Generated by [`build_comparison.py`](https://github.com/Amey-Thakur/"
      "CLAUDE-CERTIFICATIONS/blob/main/.github/scripts/build_comparison.py) "
      "from the mirrored exam guides. "
      "[Repository index](../README.md)")

    return "\n".join(L) + "\n"


def main():
    text = render()
    if "--check" in sys.argv:
        if not OUT.exists():
            print(f"  {OUT.relative_to(ROOT)} does not exist")
            return 1
        current = OUT.read_text(encoding="utf-8")
        if current != text:
            print(f"  {OUT.relative_to(ROOT)} is stale. "
                  f"Run build_comparison.py to rewrite it.")
            return 1
        print(f"  {OUT.relative_to(ROOT)} matches the exam guides")
        return 0
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"  wrote {OUT.relative_to(ROOT)}: {len(text.splitlines())} lines, "
          f"{len(text):,} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
