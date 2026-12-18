#!/usr/bin/env bash
# Assemble the MkDocs source tree from the repository's canonical files.
# The repository stays the single source of truth; this script only copies
# and adjusts links that would otherwise point outside the site.
set -euo pipefail

rm -rf site-src
mkdir -p site-src/assets site-src/stylesheets site-src/javascripts

cp -r associate-foundations developer-foundations developer-professional architect-foundations architect-professional guide certificates archive ja site-src/
cp -r .github/assets/logos site-src/assets/logos
cp question-bank.json site-src/assets/question-bank.json
cp .github/pages/dropdown.js site-src/javascripts/dropdown.js
cp .github/pages/js/*.js site-src/javascripts/
cp .github/assets/tracker.json site-src/assets/tracker.json
cp .github/assets/flashcards.json site-src/assets/flashcards.json
cp flashcards.tsv site-src/assets/flashcards.tsv
cp .github/assets/*.png .github/assets/*.svg .github/assets/*.jpg site-src/assets/
cp .github/assets/*.gif site-src/assets/
cp claude-certifications-companion.pdf site-src/assets/
# The offline editions, served from the site as well as from the
# repository, so a phone browser can reach them without GitHub.
mkdir -p site-src/downloads
cp downloads/*.epub site-src/downloads/
cp PASSED.md site-src/passed.md
cp CHANGELOG.md site-src/changelog.md
# Same as PASSED.md: a root-level file's footer points at README.md,
# which on the site is index.md. Confined to this one file.
sed -i 's|(README.md)|(index.md)|g' site-src/changelog.md
# PASSED.md sits at the repository root, so its footer points at README.md,
# which on the site is index.md. The rewrite is confined to this one file:
# every exam page also links "README.md" and means its own folder's guide,
# and rewriting those would break all five.
sed -i 's|(README.md)|(index.md)|g' site-src/passed.md
rm -f site-src/assets/logos/README.md
cp .github/pages/extra.css site-src/stylesheets/extra.css
cp .github/pages/index.md site-src/index.md
# Files that must be served from the site root rather than as pages: search
# engine ownership proofs such as the IndexNow key and Google's verification
# file. Anything dropped in site-root/ is published at the top of the site.
cp .github/pages/site-root/* site-src/ 2>/dev/null || true
rm -f site-src/README.md

# The certificates page opens with an HTML-centered header that GitHub
# renders but MkDocs does not; swap it for a site-native markdown header.
n=$(grep -n -m1 '</div>' site-src/certificates/README.md | cut -d: -f1)
{ cat .github/pages/certificates-header.md; tail -n +$((n + 1)) site-src/certificates/README.md; } > site-src/certificates/README.md.tmp
mv site-src/certificates/README.md.tmp site-src/certificates/README.md

# YouTube thumbnail links become real embedded players on the site;
# GitHub keeps the clickable thumbnails, which it renders and iframes it does not.
PYBIN=""
for candidate in python3 python py; do
  if "$candidate" -c "import sys" >/dev/null 2>&1; then PYBIN="$candidate"; break; fi
done
"$PYBIN" - <<'PY'
import re
from pathlib import Path
pattern = re.compile(r'\[!\[([^\]]*)\]\(https://img\.youtube\.com/vi/([\w-]+)/hqdefault\.jpg\)\]\(https://www\.youtube\.com/watch\?v=[\w-]+\)')
def repl(m):
    title, vid = m.group(1), m.group(2)
    return (f'<div class="video-embed"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" '
            f'title="{title}" frameborder="0" loading="lazy" '
            f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" '
            f'allowfullscreen></iframe></div>')
for md in Path('site-src').rglob('*.md'):
    t = md.read_text(encoding='utf-8')
    new = pattern.sub(repl, t)
    if new != t:
        md.write_text(new, encoding='utf-8')
PY

# GitHub alert blockquotes become Material admonitions, so the same markup
# renders as a themed callout in both places.
"$PYBIN" - <<'PY'
import re
from pathlib import Path
KINDS = {"NOTE": "note", "TIP": "tip", "IMPORTANT": "info",
         "WARNING": "warning", "CAUTION": "danger"}
pattern = re.compile(r'^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\n((?:^>.*\n?)*)', re.M)
def repl(m):
    kind = KINDS[m.group(1)]
    body = [re.sub(r'^> ?', '', line) for line in m.group(2).rstrip('\n').split('\n')]
    indented = '\n'.join('    ' + line if line.strip() else '' for line in body)
    return f'!!! {kind}\n\n{indented}\n'
for md in Path('site-src').rglob('*.md'):
    t = md.read_text(encoding='utf-8')
    new = pattern.sub(repl, t)
    if new != t:
        md.write_text(new, encoding='utf-8')
PY

# GitHub-friendly <details> blocks become Material's native collapsible
# callouts on the site, so the markdown inside them renders properly.
PYBIN=""
for candidate in python3 python py; do
  if "$candidate" -c "import sys" >/dev/null 2>&1; then PYBIN="$candidate"; break; fi
done
"$PYBIN" - <<'PY'
import re
from pathlib import Path
pattern = re.compile(r'<details><summary>(.*?)</summary>\n\n(.*?)\n\n</details>', re.S)
def repl(m):
    title, body = m.group(1), m.group(2)
    indented = '\n'.join('    ' + line if line.strip() else '' for line in body.split('\n'))
    return f'??? success "{title}"\n\n{indented}'
for md in Path('site-src').rglob('*.md'):
    t = md.read_text(encoding='utf-8')
    new = pattern.sub(repl, t)
    if new != t:
        md.write_text(new, encoding='utf-8')
PY

# Re-attach the widget scripts, which are kept out of the markdown so that
# GitHub does not render their source as page text.
attach() {
  printf '
<script src="%s"></script>
' "$2" >> "site-src/$1"
}
# icon.js defines the helper the widget scripts use to put an icon in a
# button, so it is attached first on every page that builds buttons. It
# cannot go in extra_javascript: the theme loads that after the page body,
# which is after these scripts have already run.
attach guide/tracker.md    ../javascripts/icon.js
attach guide/tracker.md    ../javascripts/tracker.js
attach guide/quiz.md       ../javascripts/icon.js
attach guide/quiz.md       ../javascripts/quiz.js
attach guide/exam-simulator.md ../javascripts/icon.js
attach guide/exam-simulator.md ../javascripts/exam.js
attach guide/flashcards.md ../javascripts/icon.js
attach guide/flashcards.md ../javascripts/flashcards.js
attach index.md            javascripts/home.js

# Search engines get a per-page meta description, injected here so the
# repository markdown stays clean, and a robots.txt pointing at the sitemap.
PYBIN=""
for candidate in python3 python py; do
  if "$candidate" -c "import sys" >/dev/null 2>&1; then PYBIN="$candidate"; break; fi
done
"$PYBIN" - <<'PY'
import json
import re
from pathlib import Path
for rel, desc in json.loads(Path('.github/pages/descriptions.json').read_text(encoding='utf-8')).items():
    p = Path('site-src') / rel
    text = p.read_text(encoding='utf-8')
    if not text.startswith('---'):
        # Quoted: descriptions contain colons, which are YAML mapping syntax unquoted.
        safe = desc.replace('"', "'")
        # The nav label is short and repeats across the five exams, so the
        # page title comes from the page's own heading instead. Material
        # prefers a frontmatter title for <title>; the nav keeps its label.
        head = re.search('^# (.+)$', text, re.M)
        title = head.group(1).strip().replace('"', chr(39)) if head else ''
        fm = ['---', 'description: "' + safe + '"']
        if title and title != 'Claude Certifications':
            fm.append('title: "' + title + '"')
        fm += ['---', '', text]
        p.write_text(chr(10).join(fm), encoding='utf-8')
PY
printf 'User-agent: *\nAllow: /\nSitemap: https://amey-thakur.github.io/CLAUDE-CERTIFICATIONS/sitemap.xml\n' > site-src/robots.txt

# Links that leave the site are pointed at the repository on GitHub;
# repository-root links are pointed at the site's home page.
BLOB="https://github.com/Amey-Thakur/CLAUDE-CERTIFICATIONS/blob/main"
# Every dot here is escaped. Unescaped, "." is any character in a sed basic
# regular expression, so "(../README.md)" also matched "(ja/README.md)" and
# rewrote the link to the Japanese edition into "(../index.md)". That stayed
# invisible until a two-character directory existed to be hit by it.
find site-src -name '*.md' -exec sed -i \
  -e "s|(\.\./\.github/CONTRIBUTING\.md#discussions)|(${BLOB}/.github/CONTRIBUTING.md#discussions)|g" \
  -e "s|(\.\./README\.md)|(../index.md)|g" \
  -e "s|(\.\./CHANGELOG\.md)|(../changelog.md)|g" \
  -e "s|(\.\./README\.md#|(../index.md#|g" \
  -e "s|(\.\./\.\./README\.md)|(../../index.md)|g" \
  -e "s|(\.\./\.\./README\.md#|(../../index.md#|g" \
  -e "s|(\.\./\.github/assets/|(../assets/|g" \
  -e "s|(\.\./flashcards\.tsv)|(../assets/flashcards.tsv)|g" \
  -e 's|href="\([^"]*\)\.md"|href="\1.html"|g' \
  {} +
