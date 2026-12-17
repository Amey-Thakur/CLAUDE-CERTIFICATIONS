#!/usr/bin/env python3
"""Check that the citation metadata still matches the release it claims to describe.

CITATION.cff and codemeta.json both carry a version and a date. Nothing forces
them to be updated when a release is tagged, so they drift silently: a reader
who cites this repository gets a version number that was true three releases
ago, and the "Cite this repository" button hands them the wrong reference.

That is exactly what happened between v1.2.0 and v1.5.0, and neither file
complained, because they agreed with each other. Agreement is therefore not
enough on its own. This compares them to the newest tag as well.

Usage:
    python .github/scripts/check_metadata.py

The tag comparison is skipped when no tags are present, so a shallow checkout or
a fresh fork does not fail for a reason the author cannot fix. In CI, fetch tags
so the check actually runs.

Metadata ahead of the newest tag is reported but not failed. The commit that
bumps the version is pushed before the release is cut from it, so the tag does
not exist yet when CI reads that commit; failing there marked every release
commit red for a state that resolved itself minutes later. Metadata behind the
newest tag is the drift this exists to catch, and still fails.
"""

import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def as_version(text):
    """A version as numbers, so 1.10.1 sorts above 1.9.0 rather than below it."""
    return tuple(int(p) for p in text.split("."))


def newest_tag():
    """The highest version tag, or None when the checkout has no tags."""
    try:
        out = subprocess.run(["git", "tag", "--list", "v*"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    versions = []
    for line in out.split():
        raw = line.lstrip("v")
        if SEMVER.match(raw):
            versions.append(tuple(int(p) for p in raw.split(".")))
    if not versions:
        return None
    return ".".join(str(p) for p in max(versions))


def changelog_problems(cff_v):
    """CHANGELOG.md must open on the version the metadata claims.

    A changelog is the one place a returning reader looks to see whether a
    repository is still maintained, so a stale top entry is worse than no
    changelog at all: it reports the project as last touched at whatever
    version was current when somebody last remembered to write in it.
    """
    path = ROOT / "CHANGELOG.md"
    if not path.exists():
        return ["CHANGELOG.md does not exist"]
    entries = re.findall(r"^## \[v(\d+\.\d+\.\d+)\]\([^)]+\) - (\d{4}-\d{2}-\d{2})$",
                         path.read_text(encoding="utf-8"), re.M)
    if not entries:
        return ["CHANGELOG.md has no '## [vX.Y.Z](...) - YYYY-MM-DD' entries"]
    problems = []
    versions = [v for v, _ in entries]
    if versions[0] != cff_v:
        problems.append(
            f"CHANGELOG.md opens on v{versions[0]} but the metadata says "
            f"{cff_v}. The newest entry is the one a reader sees first")
    if len(set(versions)) != len(versions):
        dupes = sorted({v for v in versions if versions.count(v) > 1})
        problems.append("CHANGELOG.md lists " + ", ".join(dupes) + " twice")
    ordered = sorted(entries, key=lambda e: as_version(e[0]), reverse=True)
    if entries != ordered:
        problems.append("CHANGELOG.md is not in descending version order")
    dates = [d for _, d in entries]
    if dates != sorted(dates, reverse=True):
        problems.append("CHANGELOG.md entry dates do not descend with versions")
    return problems


def security_txt_problems():
    """security.txt must exist, and must not have expired.

    RFC 9116 makes Expires mandatory precisely because a stale security
    contact is worse than none: a finder reads it, trusts it, and reports
    into a channel nobody is watching. An expiry only helps if something
    checks it, so this does, against the date the check runs.
    """
    path = ROOT / ".github" / "pages" / "site-root" / ".well-known" / "security.txt"
    if not path.exists():
        return [f"{path.relative_to(ROOT).as_posix()} does not exist"]
    text = path.read_text(encoding="utf-8")
    problems = []
    if not re.search(r"^Contact: \S+", text, re.M):
        problems.append("security.txt has no Contact field")
    m = re.search(r"^Expires: (\S+)", text, re.M)
    if not m:
        return problems + ["security.txt has no Expires field, which RFC 9116 requires"]
    try:
        expires = datetime.datetime.strptime(m.group(1)[:10], "%Y-%m-%d").date()
    except ValueError:
        return problems + [f"security.txt Expires is not an ISO date: {m.group(1)!r}"]
    today = datetime.date.today()
    if expires <= today:
        problems.append(
            f"security.txt expired on {expires}. Reissue it with a date "
            f"inside a year of today, or take the file down")
    elif (expires - today).days < 30:
        problems.append(
            f"security.txt expires on {expires}, in {(expires - today).days} "
            f"days. Reissue it before it lapses")
    return problems


def main():
    problems = []

    cff_text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    cff_version = re.search(r'^version: "([^"]+)"', cff_text, re.M)
    cff_date = re.search(r'^date-released: "([^"]+)"', cff_text, re.M)
    header_date = re.search(r"^# Date: (\S+)", cff_text, re.M)

    meta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))

    if not cff_version:
        problems.append("CITATION.cff has no version field")
    if not cff_date:
        problems.append("CITATION.cff has no date-released field")
    if problems:
        for p in problems:
            print(f"  FAIL  {p}")
        return 1

    cff_v, cff_d = cff_version.group(1), cff_date.group(1)
    meta_v, meta_d = meta.get("version"), meta.get("dateModified")

    for label, value in (("CITATION.cff version", cff_v),
                         ("codemeta.json version", meta_v)):
        if not value or not SEMVER.match(value):
            problems.append(f"{label} is not a semantic version: {value!r}")
    for label, value in (("CITATION.cff date-released", cff_d),
                         ("codemeta.json dateModified", meta_d)):
        if not value or not DATE.match(value):
            problems.append(f"{label} is not an ISO date: {value!r}")

    if cff_v != meta_v:
        problems.append(
            f"version disagrees: CITATION.cff says {cff_v}, codemeta.json says {meta_v}")

    # These two fields are not the same thing, and an earlier version of this
    # script wrongly demanded they match. `date-released` is when this version
    # was released and must not move afterwards; `dateModified` is when the
    # repository last changed and moves whenever anything is edited. The real
    # constraint is ordering.
    # Guarded because these comparisons used to raise TypeError when a field
    # was absent, which replaced the diagnosis collected just above with a
    # traceback: CI went red without saying what to fix.
    if meta_d and cff_d and meta_d < cff_d:
        problems.append(
            f"codemeta.json dateModified {meta_d} is before the release date "
            f"{cff_d}; the repository cannot have been modified before it shipped")
    if header_date and cff_d and header_date.group(1) < cff_d:
        problems.append(
            f"CITATION.cff header comment says {header_date.group(1)}, "
            f"which is before date-released {cff_d}")
    if meta.get("dateCreated") and meta_d and meta["dateCreated"] > meta_d:
        problems.append(
            f"codemeta.json dateModified {meta_d} is before "
            f"dateCreated {meta['dateCreated']}")

    tag = newest_tag()
    if tag is None:
        print("  no tags in this checkout, so the release comparison is skipped")
    elif tag == cff_v:
        print(f"  metadata matches the newest tag, v{tag}")
    elif as_version(cff_v) > as_version(tag):
        # The commit that bumps the version is always pushed before the tag
        # exists, because the release is cut from that commit. Failing here
        # would put a red mark on every release commit ever made, for a state
        # that resolves itself minutes later. It is still reported, so a bump
        # that never becomes a release stays visible.
        print(f"  metadata says {cff_v} and the newest tag is v{tag}: "
              f"a release is pending, which is the expected state between "
              f"bumping the version and tagging it")
    else:
        problems.append(
            f"newest tag is v{tag} but the metadata says {cff_v}, which is "
            f"older. Bump both files to the release they should describe")

    problems += changelog_problems(cff_v)
    problems += security_txt_problems()

    for p in problems:
        print(f"  FAIL  {p}")
    if problems:
        print(f"\n  {len(problems)} problem(s).")
        return 1
    print(f"  version {cff_v}, dated {cff_d}, consistent across both files "
          f"and the changelog")
    return 0


if __name__ == "__main__":
    sys.exit(main())
