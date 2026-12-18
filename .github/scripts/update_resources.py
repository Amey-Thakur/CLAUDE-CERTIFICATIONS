#!/usr/bin/env python3
"""Refresh the mirrored official PDFs from their canonical sources.

Downloads every document listed in RESOURCES, verifies it is a valid PDF,
and replaces the local copy only when the content actually changed.
Standard library only.

Usage:
    python .github/scripts/update_resources.py          # download and update
    python .github/scripts/update_resources.py --check  # report reachability only
"""

import hashlib
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent

S3 = (
    "https://everpath-course-content.s3-accelerate.amazonaws.com/"
    "instructor%2F{instructor}%2Fpublic%2F{doc}"
)

# Every exam guide is served from cc.sj-cdn.net, which is where the
# certifications page links them.
#
# The four original guides were mirrored from the S3 host until 29 November
# 2026. Those S3 URLs still answer 200, and they still serve the superseded
# version 1.0 of July 2026: they are frozen, not canonical. Pointing the
# mirrors at them meant this script could report "unchanged" forever while
# the program moved to version 1.1 twice, which is exactly what happened.
# Nothing may be mirrored from that host again without checking the version
# in the PDF against the certifications page.
CDN = "https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/{doc}"

RESOURCES = {
    # exam-guide.pdf is always the guide in force. From 7 December 2026 that
    # is the revised edition for these three; the edition it replaced is kept
    # beside it as exam-guide-2026-11.pdf.
    "associate-foundations/exam-guide.pdf": CDN.format(
        doc="1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf",
    ),
    "developer-foundations/exam-guide.pdf": CDN.format(
        doc="1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf",
    ),
    "architect-professional/exam-guide.pdf": CDN.format(
        doc="1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf",
    ),
    # The Japanese editions of the same five guides. Both languages are
    # offered at the exam, Anthropic publishes a guide for each, and the
    # Japanese pages in ja/ are built from these rather than from a
    # translation of the English, so the domain names on them are the ones
    # Anthropic prints. Three carry the 7 December revision and two do not,
    # which is the same split as the English side.
    "associate-foundations/exam-guide-ja.pdf": CDN.format(
        doc="1794946680/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7_Japanese.pdf",
    ),
    "developer-foundations/exam-guide-ja.pdf": CDN.format(
        doc="1794946795/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7_Japanese.pdf",
    ),
    "architect-professional/exam-guide-ja.pdf": CDN.format(
        doc="1794946484/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7_Japanese.pdf",
    ),
    "developer-professional/exam-guide-ja.pdf": CDN.format(
        doc="1794947417/Claude_Certified_Developer-Professional_Exam_Guide_Japanese.pdf",
    ),
    "architect-foundations/exam-guide-ja.pdf": CDN.format(
        doc="1794946295/Claude_Certified_Architect_-_Foundations_Exam_Guide_Japanese.pdf",
    ),
    # Not revised: their current guides are the guides for every date.
    "architect-foundations/exam-guide.pdf": CDN.format(
        doc="1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf",
    ),
    "developer-professional/exam-guide.pdf": CDN.format(
        doc="1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf",
    ),
    # Superseded on 7 December 2026, still served and still mirrored: these
    # are the papers anyone who sat before that date was examined on, and the
    # program changes page cites them.
    "associate-foundations/exam-guide-2026-11.pdf": CDN.format(
        doc="1794946524/Claude_Certified_Associate_-_Foundations_Exam_Guide.pdf",
    ),
    "developer-foundations/exam-guide-2026-11.pdf": CDN.format(
        doc="1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf",
    ),
    "architect-professional/exam-guide-2026-11.pdf": CDN.format(
        doc="1794946331/Claude_Certified_Architect_-_Professional_Exam_Guide.pdf",
    ),
    "guide/anthropic-certification-exam-policy.pdf": S3.format(
        instructor="34hhd92iyp94a0gtbr15cy5jk",
        doc="1782870704%2FAnthropic+Certification+Exam+Policy.pdf",
    ),
    "guide/certification-terms-and-conditions.pdf": S3.format(
        instructor="34hhd92iyp94a0gtbr15cy5jk",
        doc="1782870634%2FCertification+Terms+and+Conditions.pdf",
    ),
    "guide/exam-registration-guide.pdf": S3.format(
        instructor="6nizmqk8tpzpfjvt6qmmav7rh",
        doc="1783542947%2FClaude+Certification+Program+-+Exam+Registration+Guide.pdf",
    ),
}


MAX_BYTES = 32 * 1024 * 1024


def fetch(url: str) -> bytes:
    """Download one mirrored document.

    Two guards, because this writes into the repository from the network. The
    response is capped so a misbehaving host cannot exhaust memory, and the
    URL that actually served the bytes has to still be HTTPS: redirects are
    followed by default, and a redirect to plaintext would let anything on the
    path substitute the document.
    """
    if not url.lower().startswith("https://"):
        raise OSError(f"refusing a non-HTTPS source: {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "claude-certifications-updater"})
    with urllib.request.urlopen(request, timeout=60) as response:
        if not response.geturl().lower().startswith("https://"):
            raise OSError(f"redirected off HTTPS to {response.geturl()}")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise OSError(f"response exceeds {MAX_BYTES // 1024 // 1024} MB")
    return data


def main() -> int:
    check_only = "--check" in sys.argv
    failures = 0
    drifted = 0

    for relative_path, url in RESOURCES.items():
        local = REPO_ROOT / relative_path
        label = relative_path.replace("guide/", "")

        try:
            data = fetch(url)
        except OSError as error:
            print(f"FAIL      {label}: {error}")
            failures += 1
            continue

        if not data.startswith(b"%PDF"):
            print(f"FAIL      {label}: response is not a PDF ({len(data)} bytes)")
            failures += 1
            continue

        new_hash = hashlib.sha256(data).hexdigest()
        old_hash = hashlib.sha256(local.read_bytes()).hexdigest() if local.exists() else None

        if check_only:
            # --check used to print "reachable" and stop here, before the
            # comparison below. That made it structurally incapable of
            # reporting the one thing it exists to report, and it stayed
            # quiet through two upstream revisions. It now compares.
            if new_hash == old_hash:
                print(f"ok        {label}: unchanged upstream, {len(data)} bytes")
            else:
                state = "DIFFERS" if old_hash else "MISSING"
                print(f"{state}   {label}: upstream is {len(data)} bytes, "
                      f"sha256 {new_hash[:12]}; local copy "
                      f"{'is ' + old_hash[:12] if old_hash else 'does not exist'}")
                drifted += 1
            continue

        if new_hash == old_hash:
            print(f"unchanged {label}")
        else:
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_bytes(data)
            state = "updated" if old_hash else "added"
            print(f"{state.upper():9} {label}: {len(data)} bytes, sha256 {new_hash[:12]}")

    if failures:
        print(f"\n{failures} document(s) failed. If a source URL moved, find the new link on")
        print("https://anthropic-partners.skilljar.com/page/partner-certifications and update RESOURCES.")
    elif drifted:
        print(f"\n{drifted} mirrored document(s) no longer match their source. Run this script")
        print("without --check to refresh them, then re-read every figure they support:")
        print("the exam facts tables, the cheat sheets, build_images.py CERTS, finalize.py")
        print("EXAMS and pages/js/exam.js all restate numbers that come out of these PDFs.")
    elif not check_only:
        print("\nDone. If files changed: review them, update the dates in guide/official-sources.md,")
        print("check the affected docs pages, and note the change in the next release.")

    return 1 if (failures or drifted) else 0


if __name__ == "__main__":
    raise SystemExit(main())
