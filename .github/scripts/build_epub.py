#!/usr/bin/env python3
# Name: build_epub.py
# Purpose: Build one EPUB 3 edition of each exam's material, for e-readers.
# Description: Assembles each exam directory's markdown into a single book, so
#   the guide, notes, cheat sheet, practice questions and three mock exams can
#   be read on a phone, a Kindle or a Kobo, offline, away from a browser.
#
# Why this exists. Everything in this repository was readable in two places:
#   on GitHub and on the website, both of which need a screen and a connection.
#   The one format a candidate actually revises in, on a train or in the hour
#   before an exam, was missing. A PDF is not a substitute: it reflows badly on
#   a phone and not at all on an e-reader.
#
# Why it is written by hand rather than with pandoc. An EPUB is a ZIP of XHTML
#   with a manifest, and writing it directly costs about two hundred lines and
#   no new dependency. Pandoc is not on this machine and is not installed on
#   the runner, and adding it would make a check that currently runs anywhere
#   run only where someone remembered to install it.
#
# Usage:
#   python .github/scripts/build_epub.py           build every edition
#   python .github/scripts/build_epub.py --check   fail if any is out of date

import hashlib
import html
import re
import sys
import zipfile
from pathlib import Path

try:
    import markdown
except ImportError:
    print("  the markdown package is required: pip install markdown")
    sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_images import AUTHOR, ROOT, record_build  # noqa: E402
from build_comparison import DISPLAY, ORDER, facts  # noqa: E402

OUT = ROOT / "downloads"
SITE = "https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS"
GITHUB = "https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"

#: The reading order inside a book, and the title each file gets. The repo's
#: own filenames are not chapter titles: "README" means nothing on a contents
#: page, and a reader opening the book wants the exam first and the mock exams
#: last, which is not alphabetical order.
CHAPTERS = [
    ("README.md", "The exam"),
    ("notes.md", "Study notes"),
    ("cheat-sheet.md", "Cheat sheet"),
    ("practice-questions.md", "Practice questions"),
    ("mock-exam-1.md", "Mock exam 1"),
    ("mock-exam-2.md", "Mock exam 2"),
    ("mock-exam-3.md", "Mock exam 3"),
]

#: Images above this never earn their size in a book that someone syncs over a
#: phone connection. The animated charts are the ones this excludes, and they
#: are the ones an e-reader would show as a single frozen frame anyway.
MAX_IMAGE = 900_000

CSS = """\
body { font-family: serif; line-height: 1.5; margin: 0 5%; }
h1 { font-size: 1.5em; margin: 1.2em 0 0.6em; line-height: 1.25; }
h2 { font-size: 1.22em; margin: 1.4em 0 0.5em; }
h3 { font-size: 1.08em; margin: 1.2em 0 0.4em; }
p, li { font-size: 1em; }
code { font-family: monospace; font-size: 0.92em; }
pre { font-size: 0.82em; overflow-wrap: break-word; white-space: pre-wrap;
      background: #f4f1ea; padding: 0.6em; border-radius: 4px; }
table { border-collapse: collapse; width: 100%; font-size: 0.86em;
        margin: 1em 0; }
th, td { border: 1px solid #c8c2b4; padding: 0.35em 0.5em;
         text-align: left; vertical-align: top; }
th { background: #f4f1ea; }
blockquote { margin: 1em 0; padding: 0.1em 1em; border-left: 3px solid #d97757;
             background: #faf9f5; }
img { max-width: 100%; height: auto; }
hr { border: 0; border-top: 1px solid #c8c2b4; margin: 1.6em 0; }
a { color: #a8441f; }
.cover { text-align: center; margin-top: 22%; }
.cover h1 { font-size: 2em; border: 0; }
.cover .sub { font-size: 1.1em; color: #5a5347; margin-top: 0.4em; }
.cover .meta { font-size: 0.92em; color: #5a5347; margin-top: 3em;
               line-height: 1.9; }
.note { font-size: 0.9em; color: #5a5347; font-style: italic; }
"""


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def absolutize(md, slug):
    """Turn the repo's relative links into links that work inside a book.

    Every page here links to its siblings with relative paths, which resolve
    on GitHub and on the website and nowhere else. Inside the book, links
    between chapters are rewritten to point at the chapter; everything else
    has to leave the book, so it points at the website.
    """
    inside = {f: f"{slugify(t)}.xhtml" for f, t in CHAPTERS}

    def link(m):
        text, target = m.group(1), m.group(2).strip()
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        anchor = ""
        if "#" in target:
            target, anchor = target.split("#", 1)
            anchor = "#" + anchor
        if target in inside:
            return f"[{text}]({inside[target]}{anchor})"
        if target.startswith("../"):
            return f"[{text}]({SITE}/{target[3:]}{anchor})"
        if target.endswith(".pdf"):
            return f"[{text}]({GITHUB}/raw/main/{slug}/{target})"
        return f"[{text}]({SITE}/{slug}/{target}{anchor})"

    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)", link, md)


def protect_images(md):
    """Lift images out before links are rewritten, and give them back after.

    A lookbehind is not enough. The cheat sheet figure is a linked image,
    "[![alt](figure.png)](cheat-sheet.md)", and the link pattern matches from
    the outer bracket through the INNER closing bracket, so it treats the
    figure's own path as the link target and rewrites it to a website URL.
    Every book then shipped with no embedded images, and the bug was invisible
    because the result was a valid EPUB with working links.
    """
    held = []

    def take(m):
        held.append(m.group(0))
        return f"\x00IMG{len(held) - 1}\x00"

    return re.sub(r"!\[[^\]]*\]\([^)]+\)", take, md), held


def restore_images(md, held):
    return re.sub(r"\x00IMG(\d+)\x00", lambda m: held[int(m.group(1))], md)


def collect_images(md, slug, media):
    """Embed the images a chapter uses, and link out to the ones too big.

    An animated chart is the case this is built around: it is the largest file
    in the repository and an e-reader would show one frozen frame of it, so
    the book carries a line pointing at the page where it moves.
    """
    def image(m):
        tag = m.group(0)
        src_m = re.search(r'src="([^"]+)"', tag)
        alt_m = re.search(r'alt="([^"]*)"', tag)
        alt = html.unescape(alt_m.group(1)) if alt_m else ""
        target = html.unescape(src_m.group(1)) if src_m else ""
        if target.startswith(("http://", "https://")):
            return tag
        src = (ROOT / slug / target).resolve()
        if not src.exists():
            return f'<p class="note">{html.escape(alt)}</p>'
        if src.suffix.lower() not in (".png", ".jpg", ".jpeg") or \
                src.stat().st_size > MAX_IMAGE:
            return (f'<p class="note">{html.escape(alt)} '
                    f'(<a href="{SITE}/{slug}/">see it on the website</a>)</p>')
        name = f"img/{src.name}"
        media[name] = src
        return f'<img src="../{name}" alt="{html.escape(alt)}"/>'

    # Run against the converted HTML: by this point the markdown image syntax
    # has already become <img> tags, which is what the first version of this
    # missed. It matched markdown that no longer existed and quietly embedded
    # nothing, leaving every book with its figures pointing at paths that only
    # resolve inside the repository.
    return re.sub(r"<img\b[^>]*/?>", image, md)


def demermaid(md):
    """Mermaid diagrams are web-only, so say what they were and move on."""
    return re.sub(
        r"```mermaid\n.*?\n```",
        '<p class="note">A diagram here is drawn by the website; it is not '
        'reproduced in this edition.</p>',
        md, flags=re.S)


def chapter_xhtml(title, body_html):
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" '
        'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">\n'
        f"<head><title>{html.escape(title)}</title>"
        '<meta charset="utf-8"/>'
        '<link rel="stylesheet" type="text/css" href="../style.css"/>'
        "</head>\n"
        f"<body>\n{body_html}\n</body>\n</html>\n")


def render(slug):
    """One exam's chapters as (filename, title, xhtml), plus its images."""
    media, out = {}, []
    for fname, title in CHAPTERS:
        src = ROOT / slug / fname
        if not src.exists():
            continue
        md = src.read_text(encoding="utf-8")
        # The repo's own navigation footer is a row of sibling links that
        # means nothing in a book whose contents page already lists them.
        md = re.sub(r"\n---\n\nFacts last verified[^\n]*\n?", "\n", md)
        # The resources block exists to tell a web reader that an offline
        # edition exists. Inside the offline edition it opens the first
        # chapter by offering the reader the book they are already holding.
        # The revisions block stays: a reader studying from a downloaded copy
        # is exactly the one who needs telling that a guide can be reissued.
        md = re.sub(r"<!-- resources:start -->.*?<!-- resources:end -->\n?",
                    "", md, flags=re.S)
        md, held = protect_images(md)
        md = restore_images(absolutize(md, slug), held)
        md = demermaid(md)
        body = markdown.markdown(
            md, extensions=["tables", "fenced_code", "sane_lists", "attr_list"])
        body = collect_images(body, slug, media)
        # <details> survives the markdown pass but its summary needs to be a
        # block for readers that do not implement the element at all.
        body = body.replace("<details>", '<div class="answer">').replace(
            "</details>", "</div>").replace(
            "<summary>", "<p><strong>").replace("</summary>", "</strong></p>")
        out.append((f"{slugify(title)}.xhtml", title,
                    chapter_xhtml(title, f"<h1>{html.escape(title)}</h1>\n{body}")))
    return out, media


def cover(slug):
    f = facts(slug)
    return chapter_xhtml(DISPLAY[slug], (
        '<div class="cover">\n'
        f"<h1>{html.escape(DISPLAY[slug])}</h1>\n"
        '<p class="sub">A study guide for the Anthropic Claude certification</p>\n'
        '<p class="meta">'
        f"{f['total']} questions &#183; {f['minutes']} minutes &#183; "
        f"{f['cut']} to pass<br/>"
        f"Compiled by {html.escape(AUTHOR)}<br/>"
        f'<a href="{GITHUB}">{GITHUB.split("//")[1]}</a>'
        "</p>\n</div>"))


def opf(slug, chapters, media):
    items, spine = [], []
    uid = f"urn:uuid:{hashlib.sha1(slug.encode()).hexdigest()}"
    for i, (name, _title, _x) in enumerate(chapters):
        items.append(f'<item id="c{i}" href="text/{name}" '
                     f'media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="c{i}"/>')
    for i, name in enumerate(sorted(media)):
        mime = "image/jpeg" if name.lower().endswith((".jpg", ".jpeg")) else "image/png"
        items.append(f'<item id="m{i}" href="{name}" media-type="{mime}"/>')
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
        'unique-identifier="pub-id">\n'
        '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'    <dc:identifier id="pub-id">{uid}</dc:identifier>\n'
        f"    <dc:title>{html.escape(DISPLAY[slug])}: a study guide</dc:title>\n"
        f"    <dc:creator>{html.escape(AUTHOR)}</dc:creator>\n"
        "    <dc:language>en</dc:language>\n"
        f"    <dc:description>Study guide, notes, cheat sheet, practice "
        f"questions and three mock exams for the "
        f"{html.escape(DISPLAY[slug])} Claude certification.</dc:description>\n"
        '    <meta property="dcterms:modified">2026-12-12T00:00:00Z</meta>\n'
        "  </metadata>\n"
        "  <manifest>\n"
        '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" '
        'properties="nav"/>\n'
        '    <item id="css" href="style.css" media-type="text/css"/>\n'
        + "".join(f"    {i}\n" for i in items) +
        "  </manifest>\n"
        f'  <spine>\n{"".join(f"    {s}{chr(10)}" for s in spine)}  </spine>\n'
        "</package>\n")


def nav(chapters):
    links = "".join(
        f'      <li><a href="text/{name}">{html.escape(title)}</a></li>\n'
        for name, title, _ in chapters if title)
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" '
        'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">\n'
        "<head><title>Contents</title><meta charset=\"utf-8\"/></head>\n"
        '<body>\n  <nav epub:type="toc" id="toc">\n    <h1>Contents</h1>\n'
        f"    <ol>\n{links}    </ol>\n  </nav>\n</body>\n</html>\n")


def build_one(slug):
    chapters, media = render(slug)
    chapters.insert(0, ("cover.xhtml", "", cover(slug)))
    named = [(n, t, x) for n, t, x in chapters]

    path = OUT / f"{slug}-study-guide.epub"
    OUT.mkdir(exist_ok=True)
    # Written with fixed timestamps so an unchanged source produces an
    # unchanged file, which is what lets --check mean anything.
    with zipfile.ZipFile(path, "w") as z:
        info = zipfile.ZipInfo("mimetype", (2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED
        z.writestr(info, "application/epub+zip")

        def put(name, data):
            i = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, data)

        put("META-INF/container.xml",
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<container version="1.0" '
            'xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
            '  <rootfiles><rootfile full-path="OEBPS/content.opf" '
            'media-type="application/oebps-package+xml"/></rootfiles>\n'
            "</container>\n")
        put("OEBPS/content.opf", opf(slug, named, media))
        put("OEBPS/nav.xhtml", nav(named))
        put("OEBPS/style.css", CSS)
        for name, _title, xhtml in named:
            put(f"OEBPS/text/{name}", xhtml)
        for name, src in sorted(media.items()):
            put(f"OEBPS/{name}", src.read_bytes())
    return path, len(named), len(media)


def inputs():
    files = [Path(__file__)]
    for slug in ORDER:
        files += [ROOT / slug / f for f, _ in CHAPTERS if (ROOT / slug / f).exists()]
        files.append(ROOT / slug / "exam-guide.pdf")
    return files


def main():
    if "--check" in sys.argv:
        missing = [s for s in ORDER
                   if not (OUT / f"{s}-study-guide.epub").exists()]
        if missing:
            print(f"  no EPUB for: {', '.join(missing)}")
            print("  run: python .github/scripts/build_epub.py")
            return 1
        # Rebuilt and compared rather than hashed against the manifest,
        # because unlike the images and the companion these need no browser
        # and no font the runner lacks.
        #
        # The comparison is entry by entry, not byte by byte over the whole
        # archive. A zip's bytes depend on the zlib that wrote them, so a
        # whole-file comparison fails across platforms for reasons that have
        # nothing to do with the content, and says nothing about which part
        # moved. This reports the entry and the first differing line, so a
        # failure on a runner is diagnosable from its log alone.
        import difflib

        def entries(path):
            with zipfile.ZipFile(path) as z:
                return {n: z.read(n) for n in z.namelist()}

        drift = {}
        for slug in ORDER:
            path = OUT / f"{slug}-study-guide.epub"
            before_bytes = path.read_bytes()
            before = entries(path)
            build_one(slug)
            after = entries(path)
            path.write_bytes(before_bytes)
            problems = []
            for name in sorted(set(before) | set(after)):
                if name not in before:
                    problems.append((name, "only in the rebuild", []))
                elif name not in after:
                    problems.append((name, "only in the committed file", []))
                elif before[name] != after[name]:
                    detail = []
                    if name.endswith((".xhtml", ".opf", ".css")):
                        a = before[name].decode("utf-8", "replace").splitlines()
                        b = after[name].decode("utf-8", "replace").splitlines()
                        detail = [line for line in difflib.unified_diff(
                            a, b, "committed", "rebuilt", n=0, lineterm="")][:8]
                    problems.append((name, "contents differ", detail))
            if problems:
                drift[slug] = problems

        if drift:
            print("  these EPUBs are not what their sources now produce:")
            for slug, problems in drift.items():
                print(f"    {slug}-study-guide.epub")
                for name, what, detail in problems:
                    print(f"      {name}: {what}")
                    for line in detail:
                        print(f"        {line}")
            print("\n  Rebuild and commit them:")
            print("    python .github/scripts/build_epub.py")
            return 1
        print(f"  all {len(ORDER)} EPUB editions match their sources.")
        return 0

    total = 0
    for slug in ORDER:
        path, chapters, images = build_one(slug)
        kb = path.stat().st_size // 1024
        total += path.stat().st_size
        print(f"    {path.name}: {chapters} chapters, {images} images, {kb} KB")
    print(f"  {len(ORDER)} editions, {total // 1024} KB in total")
    record_build("epub", inputs())
    return 0


if __name__ == "__main__":
    sys.exit(main())
