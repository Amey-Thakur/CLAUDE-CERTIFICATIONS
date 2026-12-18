#!/usr/bin/env python3
"""Build question-bank.json from the practice and mock exam markdown.

The markdown pages stay the human-readable source of truth; this produces the
machine-readable bank that mock_exam.py and the website quiz consume, so a
question is never written twice. Standard library only.

Usage:
    python .github/scripts/build_question_bank.py
    python .github/scripts/build_question_bank.py --check   # verify, do not write
"""

import collections
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT / ".github" / "scripts"))
from build_images import CERTS            # noqa: E402
from build_exam_resources import apportion, page_domains  # noqa: E402

EXAMS = {
    "associate-foundations": "Claude Certified Associate - Foundations",
    "developer-foundations": "Claude Certified Developer - Foundations",
    "developer-professional": "Claude Certified Developer - Professional",
    "architect-foundations": "Claude Certified Architect - Foundations",
    "architect-professional": "Claude Certified Architect - Professional",
}

OPTION_RE = re.compile(r"^- ([A-D])\. (.+)$")


def parse_options(lines, start):
    """Collect consecutive option lines beginning at start."""
    options, i = {}, start
    while i < len(lines):
        m = OPTION_RE.match(lines[i].strip())
        if m:
            options[m.group(1)] = m.group(2).strip()
            i += 1
        elif options and lines[i].strip() == "":
            i += 1
        elif options:
            break
        else:
            i += 1
            if i - start > 4:
                break
    return options, i


def _label(text):
    """Split a heading label into its scenario, where one is given, and its domain.

    Architect Foundations frames its practice questions inside the six published
    scenarios and labels them "Scenario: Domain". The separator has to be a colon:
    several real domain names contain a comma, among them "Eval, testing, and
    debugging" and "Prompting, structured output"."""
    scenario, sep, domain = text.partition(":")
    if not sep:
        return {"domain": text.strip()}
    return {"domain": domain.strip(), "scenario": scenario.strip()}


def parse_practice(path, exam):
    """Practice pages label the domain inline and answer in a details block."""
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"\n(?=\*\*\d+\. )", text)
    questions = []
    for block in blocks:
        head = re.match(r"\*\*(\d+)\. ([^.*]+)\.\*\* (.+?)(?=\n)", block, re.S)
        if not head:
            continue
        lines = block.split("\n")
        options, _ = parse_options(lines, 0)
        ans = re.search(r"<details><summary>.*?</summary>\s*\n\s*\n\*\*([A-D])\.?\*\*\s*(.+?)\n\s*\n</details>", block, re.S)
        if not (options and ans):
            continue
        questions.append({
            "id": f"{exam}-practice-{head.group(1)}",
            "exam": exam,
            "source": "practice",
            **_label(head.group(2)),
            "question": head.group(3).strip(),
            "options": options,
            "answer": ans.group(1),
            "rationale": " ".join(ans.group(2).split()),
        })
    return questions


def parse_mock(path, exam, index):
    """Mock pages hide the domain; answers live in a key table at the end.

    `index` is which of the three mocks this is. It belongs in the id because
    every mock file numbers its own questions from 1, and in the source so a
    reader can sit one specific mock rather than the pooled set."""
    text = path.read_text(encoding="utf-8")
    key = {}
    for row in re.finditer(r"^\| (\d+) \| ([A-D]) \| ([^|]+) \| ([^|]+) \|$", text, re.M):
        key[row.group(1)] = (row.group(2), row.group(3).strip(), row.group(4).strip())

    body = text.split("## Answer key")[0]
    blocks = re.split(r"\n(?=\*\*\d+\.\*\* )", body)
    questions = []
    for block in blocks:
        head = re.match(r"\*\*(\d+)\.\*\* (.+?)(?=\n)", block, re.S)
        if not head:
            continue
        num = head.group(1)
        if num not in key:
            continue
        options, _ = parse_options(block.split("\n"), 0)
        if not options:
            continue
        answer, domain, why = key[num]
        questions.append({
            "id": f"{exam}-mock{index}-{num}",
            "exam": exam,
            "source": f"mock-{index}",
            "domain": domain,
            "question": head.group(2).strip(),
            "options": options,
            "answer": answer,
            "rationale": why,
        })
    return questions


#: Domains a question may still be tagged with although the published
#: blueprint no longer lists them.
#:
#: Associate - Foundations was rewritten on 7 December 2026 and six of its
#: seven domains changed scope rather than spelling: Prompting and Task
#: Execution lost its execution half to a new workflow domain, Product and
#: Model Selection widened into Capability, Model, and Context Selection, and
#: Troubleshooting and Optimization was removed with no successor. Re-tagging
#: these 72 questions would be a judgment about each one's content, and the
#: exam page says the tags predate the revision rather than re-tagging them
#: quietly.
#:
#: The two exams whose domains were only renamed were re-tagged instead, so
#: nothing is declared for them. Anything not listed here still fails.
SUPERSEDED_DOMAINS = {
    "associate-foundations": {
        "Prompting and Task Execution",
        "Output Evaluation and Validation",
        "Product and Model Selection",
        "Workflow Integration and Solution Design",
        "Governance, Risk, and Responsible Use",
        "Troubleshooting and Optimization",
    },
}

def paper(slug):
    """How many items the real paper carries, and how many of them are scored.

    Parsed from the one fact table the images, the cards and the comparison
    page are all built from, which verify_facts.py holds to the official
    guides. The simulator deals this many items, so it is also the number the
    bank has to be able to fill domain by domain.
    """
    cert = next((c for c in CERTS if c["slug"] == slug), None)
    if cert is None:
        raise SystemExit(f"{slug}: not in the exam fact table")
    nums = [int(n) for n in re.findall(r"(\d+)", cert["items"])]
    if not nums:
        raise SystemExit(f'{slug}: no item count in {cert["items"]!r}')
    return nums[0], (nums[1] if len(nums) > 1 else nums[0])



def blueprint_domains(slug):
    """The domain names each exam publishes, read from its own study page.

    The page's chart is the published list a reader sees, so it is the name a
    question should be labeled with. Checking against it catches a question
    filed under a name that exists nowhere in the blueprint, which would split
    the per-domain score into buckets the real report does not have."""
    page = REPO_ROOT / slug / "README.md"
    if not page.exists():
        return set()
    return set(re.findall(r'^\s*"([^"]+)"\s*:\s*[\d.]+\s*$',
                          page.read_text(encoding="utf-8"), re.M))


def exam_code(slug):
    """The published exam code, read from the exam's own page.

    The code is what a candidate books under and the only short handle
    Anthropic gives these papers, so it belongs in the bank the browser is
    served rather than in a table written out a second time in JavaScript.
    """
    page = (REPO_ROOT / slug / "README.md").read_text(encoding="utf-8")
    found = re.search(r"^\| Exam code \| ([A-Z0-9-]+) \|", page, re.M)
    if not found:
        raise SystemExit(f"{slug}: no 'Exam code' row on its page")
    return found.group(1)


def build():
    bank = {"exams": {}, "questions": []}
    for slug, title in EXAMS.items():
        folder = REPO_ROOT / slug
        found = []
        found += parse_practice(folder / "practice-questions.md", slug)
        for index in (1, 2, 3):
            mock = folder / f"mock-exam-{index}.md"
            if mock.exists():
                found += parse_mock(mock, slug, index)
        items, scored = paper(slug)
        weighted = page_domains(slug)
        per_domain = collections.Counter(q["domain"] for q in found)
        share = apportion(weighted, items)
        bank["exams"][slug] = {
            "title": title,
            "code": exam_code(slug),
            "count": len(found),
            "items": items,
            "scored": scored,
            "domains": [{"name": name, "weight": weight,
                         "onPaper": share[name], "inBank": per_domain.get(name, 0)}
                        for name, weight in weighted],
        }
        bank["questions"] += found
    return bank


def main() -> int:
    bank = build()
    problems = []
    for q in bank["questions"]:
        if len(q["options"]) != 4:
            problems.append(f'{q["id"]}: {len(q["options"])} options')
        if q["answer"] not in q["options"]:
            problems.append(f'{q["id"]}: answer {q["answer"]} not among options')
        if not q["rationale"]:
            problems.append(f'{q["id"]}: empty rationale')
    seen = {}
    for q in bank["questions"]:
        seen.setdefault(q["id"], []).append(q["question"][:40])
    for qid, hits in seen.items():
        if len(hits) > 1:
            problems.append(f"{qid}: id used by {len(hits)} questions")
    for slug in bank["exams"]:
        published = blueprint_domains(slug)
        if not published:
            problems.append(f"{slug}: no domain chart found on its study page")
            continue
        used = {q["domain"] for q in bank["questions"] if q["exam"] == slug}
        for unknown in sorted(used - published - SUPERSEDED_DOMAINS.get(slug, set())):
            problems.append(f"{slug}: domain {unknown!r} is not on the published blueprint")
        stale = sorted(used & SUPERSEDED_DOMAINS.get(slug, set()))
        if stale:
            print(f"  note: {slug} has {len(stale)} domain(s) from the blueprint "
                  f"superseded on 7 December 2026, declared and not re-tagged: "
                  f"{', '.join(stale)}")
    for slug, meta in bank["exams"].items():
        if meta["count"] < 25:
            problems.append(f'{slug}: only {meta["count"]} questions parsed')

    for slug, meta in bank["exams"].items():
        print(f'{slug}: {meta["count"]} questions')
    print(f'total: {len(bank["questions"])}')

    if problems:
        print("\nproblems:")
        print("\n".join(problems))
        return 1

    if "--check" not in sys.argv:
        out = REPO_ROOT / "question-bank.json"
        out.write_text(json.dumps(bank, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {out.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
