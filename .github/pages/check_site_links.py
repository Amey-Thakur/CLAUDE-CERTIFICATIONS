#!/usr/bin/env python3
"""Every internal link in the built site must resolve to a file in the build.

The link checker in CI reads the markdown, where a relative link such as
`](../archive/2026-11-edition/README.md)` resolves against the filesystem and
passes. The site serves something else: `assemble.sh` rewrites those links and
MkDocs renames `README.md` to `index.html`, so a link that is correct in the
repository can still 404 for a visitor. This repository has shipped that defect
twice. `assemble.sh` once rewrote with an unescaped dot, so the pattern for
`(../README.md)` also matched `(ja/README.md)` and broke the link to the
Japanese edition; and the Pages artifact was once packed by a tar that excludes
dot-prefixed entries, which dropped `.well-known/security.txt` while the build
log said it had been copied and the workflow stayed green.

Both were invisible to every check that reads the sources. This one reads what
is actually served: it walks the built HTML, resolves every internal href and
src against the build directory, and fails if the target is not there. It
checks fragments too, against the ids the target page really contains, because
a link to a heading that no longer exists lands a reader at the top of a long
page with no sign that anything is wrong.

Run after the site is built and before it is packaged:

    python .github/pages/check_site_links.py
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "_site"

# Schemes a browser hands to something other than this site.
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)


class Page(HTMLParser):
    """Collect the links a page points out with, and the ids it offers."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        if a.get("id"):
            self.ids.add(a["id"])
        # MkDocs Material puts the anchor on the heading's own id, but older
        # anchor styles and hand-written anchors use a bare <a name="...">.
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])


def read(path: Path) -> Page:
    page = Page()
    page.feed(path.read_text(encoding="utf-8", errors="replace"))
    return page


def target_of(link: str, page_path: Path) -> Path | None:
    """Where a link points inside the build, or None if it leaves the site."""
    if EXTERNAL.match(link) or link.startswith("#"):
        return None
    path = urlsplit(link).path
    if not path:
        return None
    path = unquote(path)
    if path.startswith("/"):
        # Served under a project subpath, so the first segment is the repo.
        parts = [p for p in path.split("/") if p]
        if parts and parts[0] == ROOT.name:
            parts = parts[1:]
        target = SITE.joinpath(*parts) if parts else SITE
    else:
        target = (page_path.parent / path).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target


def site_root_files_served() -> list[str]:
    """Every file site-root publishes must be in the build.

    security.txt, the search-console verification files and robots.txt are
    linked from nowhere on the site, or linked only by an external URL to the
    repository, so no link check can notice them going missing. One of them
    did: the Pages artifact was packed by a tar that excludes dot-prefixed
    entries, the build log said the file had been copied, the workflow was
    green, and the URL answered 404 for days. Presence is the only thing that
    can be checked here, so it is checked directly.
    """
    source = ROOT / ".github" / "pages" / "site-root"
    if not source.is_dir():
        return [f"{source.relative_to(ROOT).as_posix()} does not exist"]
    problems = []
    for item in sorted(source.rglob("*")):
        if item.is_dir() or item.name == "README.md":
            continue
        rel = item.relative_to(source)
        served = SITE / rel
        if not served.exists():
            problems.append(
                f"site-root/{rel.as_posix()} is not in the build; "
                "a visitor gets 404 while every other check stays green")
        elif served.stat().st_size != item.stat().st_size:
            problems.append(
                f"site-root/{rel.as_posix()} is served at a different size "
                f"({served.stat().st_size} vs {item.stat().st_size} bytes)")
    return problems


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

    if not SITE.is_dir():
        print(f"  FAIL  {SITE} does not exist; build the site first")
        return 1

    html = sorted(SITE.rglob("*.html"))
    if not html:
        print(f"  FAIL  {SITE} holds no HTML")
        return 1

    pages = {p: read(p) for p in html}
    checked = 0
    missing: list[str] = []
    dead_anchor: list[str] = []

    for path, page in pages.items():
        here = path.relative_to(SITE).as_posix()
        for link in page.links:
            target = target_of(link, path)
            if target is None:
                continue
            try:
                target.relative_to(SITE)
            except ValueError:
                missing.append(f"{here} -> {link} escapes the site directory")
                continue
            checked += 1
            if not target.exists():
                missing.append(
                    f"{here} -> {link} (no {target.relative_to(SITE).as_posix()})")
                continue
            fragment = urlsplit(link).fragment
            if fragment and target.suffix == ".html":
                ids = pages[target].ids if target in pages else read(target).ids
                if unquote(fragment) not in ids:
                    dead_anchor.append(f"{here} -> {link}")

    root_problems = site_root_files_served()
    for m in root_problems:
        print(f"  FAIL  {m}")
    for m in missing:
        print(f"  FAIL  {m}")
    for m in dead_anchor:
        print(f"  FAIL  {m} (the page has no such id)")

    if missing or dead_anchor or root_problems:
        print(f"\n  {len(missing)} link(s) point at nothing, "
              f"{len(dead_anchor)} at a missing anchor, "
              f"out of {checked} internal link(s) in {len(pages)} page(s).")
        return 1

    print(f"  {checked} internal link(s) across {len(pages)} built page(s) "
          f"all resolve, fragments included, and every site-root file is served.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
