#!/usr/bin/env python3
"""Inject Open Graph, Twitter card, and JSON-LD structured data into the built site.

MkDocs Material emits a description meta tag but no social card tags, so links
shared on LinkedIn, Slack, or X would render without a preview image. This adds
them per page, reusing the title and description already in the HTML.
Run after `mkdocs build`. Standard library only.
"""

import html
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent.parent / "_site"
BASE = "https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS"
IMAGE = f"{BASE}/assets/social-preview.png"

# The language pair. The Japanese page is written separately rather than
# translated, so these are alternates of each other and not two renderings of
# one source. x-default points at English, which is where an unmatched locale
# should land given that the study material itself is English.
JA = "ja/index.html"
ALTERNATES = (
    f'<link rel="alternate" hreflang="en" href="{BASE}/">\n'
    f'<link rel="alternate" hreflang="ja" href="{BASE}/{JA}">\n'
    f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n'
)

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)

AUTHOR = {"@type": "Person", "name": "Amey Thakur", "url": "https://github.com/Amey-Thakur"}
PUBLISHER = {"@type": "Organization", "name": "Claude Certifications",
             "url": BASE, "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/logos/claude-symbol.svg"}}

ANTHROPIC = {"@type": "Organization", "name": "Anthropic",
             "url": "https://www.anthropic.com"}

# One entry per exam, so search engines can surface them individually. The fee
# and item count are the published figures, checked against the official exam
# guides by verify_facts.py on every CI run, so this table cannot quietly drift
# away from the PDFs it claims to describe.
EXAMS = [
    ("associate-foundations/index.html", "Claude Certified Associate, Foundations",
     "CCAO-F", 70, 99),
    ("developer-foundations/index.html", "Claude Certified Developer, Foundations",
     "CCDV-F", 70, 125),
    ("developer-professional/index.html", "Claude Certified Developer, Professional",
     "CCDV-P", 70, 175),
    ("architect-foundations/index.html", "Claude Certified Architect, Foundations",
     "CCAR-F", 60, 125),
    ("architect-professional/index.html", "Claude Certified Architect, Professional",
     "CCAR-P", 70, 175),
]

# The domains each paper tests, which become competencyRequired. Taken from the
# published blueprints; verify_facts.py checks these names against the guides.
COMPETENCIES = {
    # Revised with effect from 7 December 2026: six domains, five renamed,
    # Troubleshooting and Optimization removed.
    "CCAO-F": ["Task Definition and Prompting", "Output Evaluation and Quality Control",
               "Capability, Model, and Context Selection", "Workflow Design and Integration",
               "Configuration and Knowledge Management",
               "Responsible Use, Data Protection, and Governance"],
    "CCDV-F": ["Agents and Workflows", "Applications and Integration", "Claude Code",
               "Eval, Testing, and Debugging", "Model Selection and Optimization",
               "Prompt and Context Engineering", "Security and Safety", "Tools and MCP"],
    "CCDV-P": ["Advanced Agent Architecture and Orchestration",
               "Production Integration, Reliability, and Knowledge Grounding",
               "Observability and Production Monitoring",
               "Advanced Debugging and Incident Response",
               "Evaluation Engineering and Quality Assurance",
               "Cost and Latency Optimization at Scale",
               "Runtime Guardrails and Production Security",
               "Agent Fleet Operations for Software Delivery"],
    "CCAR-F": ["Agentic Architecture & Orchestration", "Tool Design & MCP Integration",
               "Claude Code Configuration & Workflows",
               "Prompt Engineering & Structured Output", "Context Management & Reliability"],
    # Revised with effect from 7 December 2026: renamed from & to and, and
    # stakeholder communication halved.
    "CCAR-P": ["Solution Design and Architecture",
               "Claude Models, Prompting, and Context Engineering", "Integration",
               "Evaluation, Testing, and Optimization", "Governance, Safety, and Risk Management",
               "Stakeholder Communication and Lifecycle Management",
               "Developer Productivity and Operational Enablement"],
}


def credential(path, name, code, items, fee):
    """The schema.org type built for certifications.

    Course describes the studying; EducationalOccupationalCredential describes
    the credential itself, which is what somebody searching "Claude
    certification" is actually looking for. Both are emitted, and they link to
    each other.
    """
    return {
        "@type": "EducationalOccupationalCredential",
        "@id": f"{BASE}/#{code.lower()}",
        "name": name,
        "alternateName": code,
        "identifier": code,
        "url": f"{BASE}/{path}",
        "description": (f"{name} ({code}), an Anthropic certification exam of {items} "
                        f"items over 120 minutes, passing at a scaled score of 720 on a "
                        f"100 to 1,000 range, listed at ${fee} USD."),
        "credentialCategory": "certificate",
        "educationalLevel": "Professional" if code.endswith("-P") else "Foundations",
        "recognizedBy": ANTHROPIC,
        "validFor": "P12M",
        "competencyRequired": COMPETENCIES.get(code, []),
        # Every exam guide is published in English and Japanese since
        # November 2026, and the exam itself can be sat in either.
        "inLanguage": ["en", "ja"],
    }

FAQ_RE = re.compile(r"<p><strong>(.*?)</strong>(.*?)</p>", re.S)
# A question standing alone in its own paragraph, answered by the next one.
FAQ_BLOCK_RE = re.compile(
    r"<p><strong>([^<]*\?)</strong></p>\s*<p>(.*?)</p>", re.S)
TAG_RE = re.compile(r"<[^>]+>")

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BANK_PATH = REPO_ROOT / "question-bank.json"
BANK = json.loads(BANK_PATH.read_text(encoding="utf-8")) if BANK_PATH.exists() else {}
QUESTIONS = BANK.get("questions", [])

# A page of questions maps to one quiz. The keys are the page, the values are
# the (exam, source) pair that selects its questions out of the bank.
# Derived from the bank rather than listed, because the list was written
# when there were four exams and Developer - Professional's 70 questions
# were silently left without quiz markup on four published pages.
QUIZ_PAGES = {}
for _slug in sorted({q["exam"] for q in QUESTIONS}) or (
        "associate-foundations", "developer-foundations", "developer-professional",
        "architect-foundations", "architect-professional"):
    QUIZ_PAGES[f"{_slug}/practice-questions.html"] = (_slug, "practice")
    for _n in (1, 2, 3):
        QUIZ_PAGES[f"{_slug}/mock-exam-{_n}.html"] = (_slug, f"mock-{_n}")


def question_dataset():
    """The question bank as a Dataset, so it is discoverable as data.

    409 original questions with answers, rationales and domain tags is the
    largest single asset here, and as a bare JSON file in a repository nothing
    was describing it to a search engine.
    """
    return {
        "@type": "Dataset",
        "@id": f"{BASE}/#question-bank",
        "name": "Claude certification practice question bank",
        "description": (
            f"{len(QUESTIONS)} original multiple-choice practice questions for the five "
            "Anthropic Claude certification exams, each with its answer, a written "
            "rationale, the exam it belongs to, and the blueprint domain it tests. "
            "Written from the published exam guides; no exam content is reproduced."),
        "creator": AUTHOR, "publisher": PUBLISHER,
        "license": "https://opensource.org/licenses/MIT",
        "isAccessibleForFree": True, "inLanguage": "en",
        "keywords": ["Claude certification", "Anthropic", "practice questions",
                     "CCAO-F", "CCDV-F", "CCDV-P", "CCAR-F", "CCAR-P", "exam preparation"],
        "distribution": {
            "@type": "DataDownload",
            "encodingFormat": "application/json",
            "contentUrl": ("https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS"
                           "/raw/main/question-bank.json"),
        },
        "measurementTechnique": "Multiple choice, single correct answer",
        "variableMeasured": ["exam", "domain", "question", "options", "answer", "rationale"],
    }


def quiz(relative, url, title):
    """Mark a page of questions up as a Quiz.

    Each question carries its options as suggestedAnswer and the correct one as
    acceptedAnswer, which is the shape search engines and assistants read. This
    is the difference between a page that mentions practice questions and a page
    whose individual questions can be surfaced as answers.
    """
    exam, source = QUIZ_PAGES[relative]
    items = [q for q in QUESTIONS
             if q.get("exam") == exam and q.get("source") == source]
    if not items:
        return None
    parts = []
    for q in items:
        options = q.get("options", {})
        answer = q.get("answer")
        if not options or answer not in options:
            continue
        parts.append({
            "@type": "Question",
            "name": text_of(q.get("question", ""), 300),
            "eduQuestionType": "Multiple choice",
            "learningResourceType": "Practice problem",
            "about": {"@type": "Thing", "name": q.get("domain", "")},
            "acceptedAnswer": {
                "@type": "Answer",
                "text": options[answer],
                "comment": {"@type": "Comment",
                            "text": text_of(q.get("rationale", ""), 400)},
            },
            "suggestedAnswer": [
                {"@type": "Answer", "text": t, "position": i}
                for i, (letter, t) in enumerate(sorted(options.items()))
                if letter != answer
            ],
        })
    if not parts:
        return None
    return {
        "@type": "Quiz",
        "@id": f"{url}#quiz",
        "name": page_name(title),
        "url": url,
        "about": {"@type": "Thing", "name": "Anthropic Claude certification"},
        "educationalLevel": "Professional" if exam.endswith("professional") else "Foundations",
        "learningResourceType": "Quiz",
        "isAccessibleForFree": True,
        "inLanguage": "en",
        "author": AUTHOR, "publisher": PUBLISHER,
        "numberOfQuestions": len(parts),
        "hasPart": parts,
    }


def text_of(fragment, limit=320):
    """Flatten a fragment to plain text, cut on a boundary rather than a count.

    This used to `return clean[:limit]`, which published answers ending
    "...scheduling the Japanes" and "...you are not at a part" into the FAQ
    structured data, where the whole string is what a search result shows.
    """
    clean = html.unescape(TAG_RE.sub("", fragment)).strip()
    clean = re.sub(r"\s+", " ", clean)
    if len(clean) <= limit:
        return clean
    # Prefer ending on a sentence; fall back to a word; never mid-word.
    window = clean[:limit]
    for end in (". ", "? ", "! "):
        cut = window.rfind(end)
        if cut > limit * 0.6:
            return window[:cut + 1]
    cut = window.rfind(" ")
    return (window[:cut] if cut > 0 else window).rstrip(",;:") + "…"


SITE_TITLE_TAIL = " - Claude Certifications"


def page_name(title):
    """The page's own name, without the suffix MkDocs appends to <title>."""
    return title[:-len(SITE_TITLE_TAIL)] if title.endswith(SITE_TITLE_TAIL) else title


def structured_data(relative, url, title, description, text):
    """The schema a page qualifies for, as a JSON-LD graph."""
    nodes = []

    if relative == "index.html":
        nodes.append({
            "@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/",
            "name": "Claude Certifications", "description": description,
            "author": AUTHOR, "publisher": PUBLISHER, "inLanguage": "en",
        })
        for path, name, code, items, fee in EXAMS:
            nodes.append({
                "@type": "Course", "url": f"{BASE}/{path}", "name": name,
                "description": f"Study guide, blueprint, practice questions, and cheat sheet for the "
                               f"{name} certification exam ({code}) from Anthropic.",
                "courseCode": code, "provider": PUBLISHER, "author": AUTHOR,
                "isAccessibleForFree": True, "inLanguage": "en",
                "about": {"@type": "Thing", "name": "Anthropic Claude certification"},
                "teaches": COMPETENCIES.get(code, []),
                "educationalCredentialAwarded": {"@id": f"{BASE}/#{code.lower()}"},
                "hasCourseInstance": {"@type": "CourseInstance",
                                      "courseMode": "online", "courseWorkload": "PT20H"},
            })
            nodes.append(credential(path, name, code, items, fee))
        nodes.append(question_dataset())
    else:
        nodes.append({
            "@type": "TechArticle", "@id": f"{url}#article", "url": url,
            "headline": title, "description": description,
            "author": AUTHOR, "publisher": PUBLISHER,
            "inLanguage": "ja" if relative == JA else "en",
            "isAccessibleForFree": True,
            "isPartOf": {"@id": f"{BASE}/#website"},
        })

    # Pages of question-and-answer pairs search engines can surface directly.
    # Both FAQ pages qualify: one answers the policy questions, the other the
    # ones people actually search for.
    if relative in ("guide/faq.html", "guide/questions.html"):
        pairs, seen = [], set()
        for pattern in (FAQ_RE, FAQ_BLOCK_RE):
            for q, a in pattern.findall(text):
                question, answer = text_of(q, 160), text_of(a)
                if not question or not answer or len(answer) <= 30:
                    continue
                # A question only earns a rich result if it is a question.
                if not question.rstrip().endswith("?"):
                    continue
                key = question.lower()
                if key in seen:
                    continue
                seen.add(key)
                pairs.append({"@type": "Question", "name": question,
                              "acceptedAnswer": {"@type": "Answer", "text": answer}})
        if pairs:
            nodes.append({"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": pairs[:30]})

    # Pages of practice questions and mock exams are quizzes, and their
    # individual questions are the part worth surfacing.
    if relative in QUIZ_PAGES:
        node = quiz(relative, url, title)
        if node:
            nodes.append(node)

    # Each exam page describes the credential it prepares for.
    for path, name, code, items, fee in EXAMS:
        if relative == path:
            nodes.append(credential(path, name, code, items, fee))
            break

    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"}]
    parts = relative.split("/")
    if len(parts) > 1:
        crumbs.append({"@type": "ListItem", "position": 2, "name": parts[0].replace("-", " ").title(),
                       "item": f"{BASE}/{parts[0]}/"})
    # The home page is its own first crumb. Appending the page again gave it
    # two positions pointing at one URL, which is not a trail.
    if relative != "index.html":
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1,
                       "name": page_name(title), "item": url})
    nodes.append({"@type": "BreadcrumbList", "itemListElement": crumbs})

    return json.dumps({"@context": "https://schema.org", "@graph": nodes},
                      ensure_ascii=False, separators=(",", ":"))
IMAGE_ALT = ("Claude Certifications: a study guide for all five Anthropic "
             "Claude certification exams")

DESC_RE = re.compile(r'<meta name="description" content="(.*?)"', re.S)


def well_known():
    """Copy .well-known/ into the built site, after MkDocs has run.

    MkDocs skips dot-directories inside docs_dir, so staging this in site-src
    silently produced nothing: the file was committed, the build was green, and
    the URL 404ed. Copying it here, after the build, is also where it belongs:
    this script already exists to make the built site answer crawlers
    correctly, and a security contact at a fixed path is the same kind of file.
    """
    src = Path(__file__).resolve().parent / "site-root" / ".well-known"
    if not src.is_dir():
        raise SystemExit(f"{src} is missing; security.txt is served from there")
    dest = SITE / ".well-known"
    dest.mkdir(exist_ok=True)
    copied = 0
    for item in sorted(src.iterdir()):
        if item.is_file():
            (dest / item.name).write_bytes(item.read_bytes())
            copied += 1
    if not copied:
        raise SystemExit(f"{src} holds no files to serve")
    print(f"  .well-known: {copied} file(s) copied into the built site")


def main() -> int:
    if not SITE.exists():
        raise SystemExit("_site not found. Run mkdocs build first.")

    well_known()

    patched = 0
    for page in SITE.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        if 'property="og:' in text:
            continue

        title_match = TITLE_RE.search(text)
        desc_match = DESC_RE.search(text)
        title = html.escape(html.unescape(title_match.group(1).strip())) if title_match else "Claude Certifications"
        description = desc_match.group(1) if desc_match else ""

        relative = page.relative_to(SITE).as_posix()
        url = f"{BASE}/" if relative == "index.html" else f"{BASE}/{relative}"

        # Every page but the home page is an article. og:type was
        # "website" on all 63, including the 57 carrying TechArticle.
        og_type = "website" if relative == "index.html" else "article"
        locale = "ja_JP" if relative == JA else "en_US"

        tags = (
            f'<meta property="og:type" content="{og_type}">\n'
            f'<meta property="og:site_name" content="Claude Certifications">\n'
            f'<meta property="og:locale" content="{locale}">\n'
            f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{description}">\n'
            f'<meta property="og:image" content="{IMAGE}">\n'
            f'<meta property="og:image:width" content="1280">\n'
            f'<meta property="og:image:height" content="640">\n'
            f'<meta property="og:image:alt" content="{IMAGE_ALT}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:title" content="{title}">\n'
            f'<meta name="twitter:description" content="{description}">\n'
            f'<meta name="twitter:image" content="{IMAGE}">\n'
            f'<meta name="twitter:image:alt" content="{IMAGE_ALT}">\n'
        )
        if relative in ("index.html", JA):
            tags += ALTERNATES
        if relative == "404.html":
            # Unlinked and out of the sitemap, but nothing said so to a
            # crawler that found it, and it had no canonical of its own.
            tags += '<meta name="robots" content="noindex, follow">\n'
        ld = structured_data(relative, url, html.unescape(title), html.unescape(description), text)
        tags += '<script type="application/ld+json">' + ld + '</script>' + chr(10)

        body = text.replace("</head>", tags + "</head>", 1)
        if relative == "index.html":
            # MkDocs emits .../index.html here while og:url, the JSON-LD
            # and every inbound link use the directory form. Two
            # canonical identities for one page; settle on the shared one.
            body = body.replace(f'<link rel="canonical" href="{BASE}/index.html">',
                                f'<link rel="canonical" href="{BASE}/">', 1)
        page.write_text(body, encoding="utf-8")
        patched += 1

    sitemap = SITE / "sitemap.xml"
    if sitemap.exists():
        raw = sitemap.read_text(encoding="utf-8")
        fixed = raw.replace(f"<loc>{BASE}/index.html</loc>", f"<loc>{BASE}/</loc>", 1)
        if fixed != raw:
            sitemap.write_text(fixed, encoding="utf-8")
            # MkDocs writes a gzipped copy alongside it, which a crawler may
            # fetch instead. Rewriting only the plain file left the compressed
            # one advertising .../index.html against the page's own canonical.
            gz = SITE / "sitemap.xml.gz"
            if gz.exists():
                import gzip
                with gzip.open(gz, "wt", encoding="utf-8") as fh:
                    fh.write(fixed)
            print("sitemap: the home page entry now matches its canonical, "
                  "in sitemap.xml and sitemap.xml.gz")

    if not patched:
        raise SystemExit(
            "no page was patched. Either _site is empty or every page "
            "already carries og: tags, and either way this did nothing.")
    print(f"social tags and structured data added to {patched} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
