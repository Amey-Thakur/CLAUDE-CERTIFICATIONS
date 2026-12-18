#!/usr/bin/env python3
"""Build the Japanese exam pages from Anthropic's Japanese exam guides.

The exams are sat in English or Japanese, and Anthropic publishes a guide in
each language. Those Japanese guides are mirrored in this repository beside
the English ones, and every domain name on the pages this writes is lifted
from them verbatim. Nothing here is translated: a candidate who books in
Japanese sees on these pages the same words that are printed in the guide
they will be examined against.

The guides are the same document in two languages, so the domains appear in
the same order in both. That is what makes the pairing safe, and it is also
what checks it: the weights read out of the Japanese guide must come out in
exactly the order the English guide prints them, and the English names read
the same way must be precisely the set already in question-bank.json. If an
edition ever reorders its domains, or the text layer changes shape, no run
of weights will line up and this fails rather than guessing.

Run it from anywhere:

    python .github/scripts/build_ja.py
    python .github/scripts/build_ja.py --check
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
BANK = json.loads((ROOT / "question-bank.json").read_text(encoding="utf-8"))
OUT = ROOT / "ja"

# Who each paper is for, in Japanese. These five lines are this repository's
# own words, not Anthropic's, and they are the only prose here that is: they
# already appear in the table on ja/README.md and are repeated so that each
# page can stand on its own.
AUDIENCE = {
    "associate-foundations": "Claudeを業務で使う非エンジニア職",
    "developer-foundations": "Claudeプラットフォーム上で開発するエンジニア",
    "developer-professional": "本番環境でClaudeを運用するエンジニア",
    "architect-foundations": "実装方針を判断する実務者",
    "architect-professional": "全社規模の本番システムを設計・統括するアーキテクト",
}

ORDER = ["associate-foundations", "developer-foundations",
         "developer-professional", "architect-foundations",
         "architect-professional"]

# A domain line in the English guide, with or without its "Domain 3:" prefix.
ENGLISH = re.compile(
    r"^(?:Domain\s*\d+\s*[:.]\s*)?([A-Z][A-Za-z,&\s\-]{4,60}?)\s*"
    r"\(?(\d{1,2})\s*%", re.M)

# The same line in the Japanese guide. This one cannot be strict about what a
# name looks like, because Japanese has no capital letter to anchor on, so it
# over-matches on sample-question prose and the run of weights decides which
# matches are the blueprint.
JAPANESE = re.compile(
    r"^(?:分野\s*\d+\s*[:：]\s*)?(.{2,48}?)\s*[（(]?\s*(\d{1,2})\s*%", re.M)


def text_of(pdf: Path) -> tuple[str, int]:
    with pymupdf.open(pdf) as doc:
        return "".join(page.get_text() for page in doc), doc.page_count


def first_of_each(pairs):
    """Drop repeats, keep the order of first appearance.

    Every guide prints its domains twice, once in the summary table and again
    as the heading of each section. The first run through is the order the
    document introduces them in.
    """
    seen, out = set(), []
    for name, weight in pairs:
        if name not in seen:
            seen.add(name)
            out.append((name, weight))
    return out


def english_domains(slug: str):
    """The English domains in the order the English guide prints them."""
    text, _ = text_of(ROOT / slug / "exam-guide.pdf")
    known = {d["name"] for d in BANK["exams"][slug]["domains"]}
    found = first_of_each((n.strip(), int(w))
                          for n, w in ENGLISH.findall(text)
                          if n.strip() in known)
    if len(found) != len(known):
        raise SystemExit(
            f"{slug}: read {len(found)} domain(s) from the English guide, "
            f"question-bank.json has {len(known)}")
    weights = {d["name"]: d["weight"] for d in BANK["exams"][slug]["domains"]}
    for name, weight in found:
        if weights[name] != weight:
            raise SystemExit(
                f"{slug}: the English guide gives {name!r} {weight}%, "
                f"question-bank.json has {weights[name]}%")
    return found


def japanese_domains(slug: str, expected: list[int]):
    """The Japanese domains, in the order the English guide prints them.

    `expected` is the English run of weights. The first stretch of the
    Japanese guide that produces exactly that run is the blueprint; anything
    else the pattern picked up is prose.
    """
    text, pages = text_of(ROOT / slug / "exam-guide-ja.pdf")
    found = first_of_each(
        (re.sub(r"^分野\s*\d+\s*[:：]\s*", "", n).strip(), int(w))
        for n, w in JAPANESE.findall(text))
    span = len(expected)
    for start in range(0, max(1, len(found) - span + 1)):
        window = found[start:start + span]
        if [w for _, w in window] == expected:
            return [n for n, _ in window], pages
    raise SystemExit(
        f"{slug}: no run of {span} domains in the Japanese guide carries the "
        f"weights the English guide prints ({expected}). The guide's text "
        f"layer or its ordering has changed; read it before trusting this.")


def fee(slug: str) -> str:
    page = (ROOT / slug / "README.md").read_text(encoding="utf-8")
    found = re.search(r"^\| Fee \| (\d+) USD", page, re.M)
    if not found:
        raise SystemExit(f"{slug}: no fee on its English page")
    return f"{found.group(1)} USD"


def edition(slug: str) -> str:
    """The guide's own version line, as the Japanese edition states it.

    Two shapes are in circulation. The four 1.1 guides print the date before
    the word, as "2026年12月7日発効", and the one guide still at 1.0 prints it
    after, as "発効：2026年11月". Both are read here rather than picking one
    and quietly producing a page with no edition on it.

    The same line carries the exam code, which is checked against the code on
    the exam's own page. That is the only thing standing between a mistyped
    mirror URL and a page confidently showing one exam's blueprint under
    another exam's name.
    """
    text, _ = text_of(ROOT / slug / "exam-guide-ja.pdf")
    version = re.search(r"バージョン\s*([\d.]+)", text)
    date = r"\d{4}年\s*\d{1,2}月(?:\s*\d{1,2}日)?"
    effective = (re.search(rf"({date})\s*発効", text)
                 or re.search(rf"発効\s*[:：]\s*({date})", text))
    if not (version and effective):
        raise SystemExit(f"{slug}: no version line in the Japanese guide")

    code = re.search(r"試験コード\s*[:：]\s*([A-Z]{4}-[A-Z])", text)
    expected = BANK["exams"][slug]["code"]
    if not code:
        raise SystemExit(f"{slug}: no exam code in the Japanese guide")
    if code.group(1) != expected:
        raise SystemExit(
            f"{slug}: its Japanese guide is for {code.group(1)}, but the "
            f"exam is {expected}. The mirrored URL points at the wrong "
            f"document.")

    return (f"バージョン{version.group(1)}"
            f"（発効：{effective.group(1).replace(' ', '')}）")


def page_for(slug: str) -> str:
    exam = BANK["exams"][slug]
    english = english_domains(slug)
    names, pages = japanese_domains(slug, [w for _, w in english])
    weights = [w for _, w in english]
    if sum(weights) != 100:
        raise SystemExit(f"{slug}: weights sum to {sum(weights)}, not 100")

    items, scored = exam["items"], exam["scored"]
    count = (f"{items}問（すべて採点対象）" if items == scored
             else f"{items}問（うち採点対象{scored}問）")

    rows = "\n".join(f"| {name} | {weight}% |"
                     for name, weight in zip(names, weights))

    # The bank stores the credential names with a hyphen; everything
    # written for a reader in this repository uses an en dash, and so
    # do the Japanese guides themselves.
    title = exam["title"].replace(" - ", " \u2013 ")

    return f"""# {title}（{exam['code']}）

[English](../{slug}/README.md) ・ [日本語トップ](README.md)

{AUDIENCE[slug]}を対象とした試験です。このページの出題範囲は、Anthropicが公開する日本語版公式試験ガイドに印刷された名称と比率をそのまま用いています。翻訳ではありません。

## 試験の概要

| 項目 | 内容 |
| --- | --- |
| 試験コード | {exam['code']} |
| 問題数 | {count} |
| 試験時間 | 120分 |
| 受験料 | {fee(slug)} |
| 合格点 | 100〜1,000点のスケールドスコアで720点 |
| 受験言語 | 英語または日本語 |
| ガイドの版 | {edition(slug)} |

## 出題範囲と比率

| 分野 | 比率 |
| --- | --- |
{rows}
| **合計** | **100%** |

## 公式試験ガイド（日本語）

[exam-guide-ja.pdf](../{slug}/exam-guide-ja.pdf)（全{pages}ページ）を本リポジトリに原本のまま収録しています。記述に食い違いがある場合は、このページではなく公式ガイドに従ってください。

## 学習教材について

本リポジトリの学習ノート、チートシート、練習問題、模擬試験、フラッシュカード、オフライン版の書籍は英語のみです。出題範囲は受験言語によって変わらないため、日本語で受験する場合も英語の教材で準備できます。

- [英語の試験ページ](../{slug}/README.md)
- [練習エンジン](../guide/quiz.md)
- [模擬試験シミュレーター](../guide/exam-simulator.md)

本リポジトリはAnthropicの公式資料ではなく、同社の承認を受けたものでもありません。
"""


def main() -> int:
    check = "--check" in sys.argv
    changed = 0
    for slug in ORDER:
        target = OUT / f"{slug}.md"
        built = page_for(slug)
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        if built != current:
            changed += 1
            if not check:
                target.write_text(built, encoding="utf-8", newline="\n")
        state = "would change" if check else ("wrote" if built != current
                                              else "unchanged")
        print(f"  {state:13} ja/{slug}.md")
    if check and changed:
        print(f"\n  {changed} Japanese page(s) are out of date; "
              f"run build_ja.py")
        return 1
    print(f"\n  {len(ORDER)} Japanese exam pages built from the mirrored "
          f"Japanese guides")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
