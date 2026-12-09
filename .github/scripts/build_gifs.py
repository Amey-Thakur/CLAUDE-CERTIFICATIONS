#!/usr/bin/env python3
"""Generate the animated study GIFs.

A still card can state a number. An animation can show a number moving, which
is the one thing worth animating about this program: on 7 December 2026 three
of the five blueprints were rewritten, and the interesting fact is not where
the weights are now but how far they travelled. Eval, Testing and Debugging
went from 2.6% of the Developer Foundations paper to 10%. A bar growing to
nearly four times its length says that better than a sentence does.

Every frame is derived. The weights come from the mirrored official guides,
read through `build_comparison.domains()` so that this file and the comparison
page can never disagree about a domain name, and the pacing arithmetic is
computed from the item counts rather than typed. Nothing here is drawn by
hand except the layout.

How it renders: all frames of one GIF are emitted into a single tall SVG, one
frame per horizontal band, rasterized in ONE headless Chrome call, then sliced
back apart by Pillow and written as an animated GIF. One Chrome invocation per
GIF rather than one per frame is the difference between seconds and minutes,
and it removes most of the ways the render can half-fail.

    py .github/scripts/build_gifs.py            # write the GIFs
    py .github/scripts/build_gifs.py --check    # fail if a GIF is missing or stale

Needs Pillow and pymupdf, and Chrome for the rasterizing step.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_comparison import domains, facts, DISPLAY, ORDER  # noqa: E402
from build_images import (brand_kicker, ASSETS, BODY, CARD, CORAL, FONT,  # noqa: E402
                          INK, MUTED, OLIVE, PAPER, RULE, TEAL, claude_symbol,
                          esc, find_chrome, footer_at, record_build)

W, H = 1000, 640
PAD = 70

#: Frames held at each end so a looping GIF reads as a before and an after
#: rather than as a pulse. The eye needs about a second on each state.
#: Every GIF is derived from the guide PDFs, so they carry the same
#: sourcing line the cards and cheat sheets do.
SOURCE_NOTE = "Facts drawn from the official Anthropic exam guides"

HOLD = 10
MOVE = 16


def ease(t):
    """Ease in and out. Linear motion reads as a progress bar, not a change."""
    return 3 * t * t - 2 * t * t * t


def frame_shell(title, kicker, note, accent=CORAL):
    """The parts every frame shares: band, heading, footer."""
    return [
        f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        f'<rect width="{W}" height="8" fill="{accent}"/>',
        claude_symbol(PAD, 46, 0.46),
        f'<text x="{PAD + 56}" y="{64}" font-size="14" font-weight="700" '
        f'letter-spacing="1.4" fill="{accent}">{esc(brand_kicker(kicker))}</text>',
        f'<text x="{PAD}" y="{128}" font-size="32" font-weight="700" '
        f'fill="{INK}">{esc(title)}</text>',
        f'<text x="{PAD}" y="{160}" font-size="16" fill="{MUTED}">{esc(note)}</text>',
        f'<line x1="{PAD}" y1="{186}" x2="{W - PAD}" y2="{186}" stroke="{RULE}"/>',
    ]


def weight_rows(rows, y0, maxw, row_h, label_w):
    """One labeled bar per domain. rows is (name, weight, color, extra)."""
    out = []
    top = max(w for _, w, _, _ in rows) if rows else 1
    scale = max(top, 22)
    for i, (name, weight, color, extra) in enumerate(rows):
        y = y0 + i * row_h
        length = max(4, maxw * weight / scale)
        out.append(f'<text x="{PAD}" y="{y + 5}" font-size="15" fill="{BODY}">'
                   f'{esc(name)}</text>')
        out.append(f'<rect x="{PAD + label_w}" y="{y - 9}" width="{maxw}" '
                   f'height="14" rx="7" fill="{CARD}" stroke="{RULE}"/>')
        out.append(f'<rect x="{PAD + label_w}" y="{y - 9}" width="{length:.1f}" '
                   f'height="14" rx="7" fill="{color}"/>')
        out.append(f'<text x="{PAD + label_w + maxw + 14}" y="{y + 5}" '
                   f'font-size="15" font-weight="700" fill="{INK}">'
                   f'{weight:.1f}%</text>' if weight % 1 else
                   f'<text x="{PAD + label_w + maxw + 14}" y="{y + 5}" '
                   f'font-size="15" font-weight="700" fill="{INK}">'
                   f'{weight:g}%</text>')
        if extra:
            out.append(f'<text x="{PAD + label_w + maxw + 76}" y="{y + 5}" '
                       f'font-size="14" fill="{CORAL}" font-weight="600">'
                       f'{esc(extra)}</text>')
    return out


def revision_gif(slug):
    """Weights travelling from the November blueprint to the current one.

    Only built for an exam whose domains map one to one across the revision.
    Associate Foundations went from seven domains to six and renamed every one
    of them, so animating it would assert a mapping the guides do not state.
    """
    new = domains(slug)
    old = {n: w for n, _, w in domains(slug, revised=False)}
    assert set(old) == {n for n, _, _ in new}, \
        f"{slug}: domains do not map one to one across the revision"

    # The headline is whichever domain moved furthest, by ratio, computed
    # rather than chosen.
    mover = max(new, key=lambda d: max(d[2] / old[d[0]], old[d[0]] / d[2]))
    ratio = mover[2] / old[mover[0]]
    direction = "up" if ratio > 1 else "down"
    factor = ratio if ratio > 1 else 1 / ratio

    steps = ([0.0] * HOLD + [ease(i / (MOVE - 1)) for i in range(MOVE)]
             + [1.0] * HOLD)
    frames = []
    for t in steps:
        rows = []
        for n, name, w_new in new:
            w_old = old[n]
            value = w_old + (w_new - w_old) * t
            if n == mover[0]:
                color = CORAL
            elif abs(w_new - w_old) >= 3:
                color = TEAL
            else:
                color = OLIVE
            moved = ""
            if t > 0.98 and abs(w_new - w_old) >= 3:
                moved = f"was {w_old:g}%"
            rows.append((name, value, color, moved))

        state = ("Until 6 December 2026" if t < 0.02 else
                 "From 7 December 2026" if t > 0.98 else "")
        body = frame_shell(
            f"{DISPLAY[slug]}: the blueprint moved",
            "December 2026 revision",
            f"{mover[1]} went {direction} {factor:.1f}x, "
            f"{old[mover[0]]:g}% to {mover[2]:g}% of the paper.",
        )
        body += weight_rows(rows, 226, 440, 40, 300)
        if state:
            # On the kicker line, not the title line: the titles here are long
            # enough to run under a right-aligned label set level with them.
            body.append(f'<text x="{W - PAD}" y="{64}" font-size="14" '
                        f'font-weight="700" text-anchor="end" '
                        f'fill="{CORAL if t > 0.98 else MUTED}">{esc(state)}</text>')
        body.append(f'<use href="#ftr" y="{H - 92}"/>')
        frames.append(body)
    return frames, [90] * HOLD + [60] * MOVE + [90] * HOLD


def weights_tour_gif():
    """Each current paper's weights in turn, for someone still choosing."""
    frames, durations = [], []
    for slug in ORDER:
        f = facts(slug)
        doms = sorted(domains(slug), key=lambda d: (-d[2], d[0]))
        rows = [(name, w, CORAL if i == 0 else (TEAL if i < 3 else OLIVE), "")
                for i, (_n, name, w) in enumerate(doms)]
        top3 = sum(d[2] for d in doms[:3])
        body = frame_shell(
            DISPLAY[slug],
            "where the weight sits",
            f"{f['total']} items, {f['scored']} scored, {f['minutes']} minutes, "
            f"{f['fee']}. Top three domains carry {top3:g}%.",
        )
        body += weight_rows(rows, 226, 400, 40, 340)
        body.append(f'<use href="#ftr" y="{H - 92}"/>')
        frames.append(body)
        durations.append(2600)
    return frames, durations


def pacing_gif():
    """Why the rhythm of a 60-item paper does not survive a 70-item one.

    Both rows share one scale: the track spans the slower pace's full duration,
    so the limit mark sits at the same x on each and the overrun is simply the
    part of the lower bar past it.
    """
    long_slug = next(s for s in ORDER if facts(s)["total"] == 70)
    short_slug = next(s for s in ORDER if facts(s)["total"] != 70)
    fl, fs = facts(long_slug), facts(short_slug)
    limit = fl["minutes"]
    items = fl["total"]
    right_min = fl["seconds"] * items / 60
    wrong_min = fs["seconds"] * items / 60
    over = wrong_min - limit
    assert wrong_min > limit, "the shorter paper's pace is supposed to overrun"

    track_x, track_w, bar_h = PAD, W - 2 * PAD, 34
    limit_frac = limit / wrong_min
    lx = track_x + track_w * limit_frac

    ROW1, ROW2 = 250, 392          # bar tops
    CAPTION = "Two rhythms on the same paper, drawn to the same clock."

    def row(y, done, pace_s, total_min, label, color, over_text=None):
        """One track, its label, its arithmetic, and optionally the overrun."""
        out = [f'<text x="{PAD}" y="{y - 14}" font-size="16" font-weight="700" '
               f'fill="{color}">{esc(label)}</text>',
               f'<rect x="{track_x}" y="{y}" width="{track_w}" height="{bar_h}" '
               f'rx="{bar_h / 2}" fill="{CARD}" stroke="{RULE}"/>']
        filled = track_w * min(done, 1.0)
        if filled > 1:
            out.append(f'<rect x="{track_x}" y="{y}" width="{filled:.1f}" '
                       f'height="{bar_h}" rx="{bar_h / 2}" fill="{color}"/>')
        # The overrun is painted only once the bar has actually passed the mark.
        if over_text and done > limit_frac:
            right = track_x + track_w * min(done, 1.0)
            out.append(f'<rect x="{lx:.1f}" y="{y}" width="{right - lx:.1f}" '
                       f'height="{bar_h}" fill="{CORAL}"/>')
        out.append(f'<text x="{PAD}" y="{y + bar_h + 30}" font-size="16" '
                   f'fill="{BODY}">{pace_s} seconds an item across {items} '
                   f'items needs {total_min:.0f} minutes</text>')
        if over_text and done > 0.985:
            out.append(f'<text x="{W - PAD}" y="{y + bar_h + 30}" font-size="17" '
                       f'font-weight="700" text-anchor="end" fill="{CORAL}">'
                       f'{esc(over_text)}</text>')
        return out

    def scene(done1, done2):
        body = frame_shell(f"{items} items, {limit} minutes", "pacing", CAPTION)
        # One limit mark for both rows, so the eye compares against one line.
        body.append(f'<line x1="{lx:.1f}" y1="{ROW1 - 34}" x2="{lx:.1f}" '
                    f'y2="{ROW2 + bar_h + 10}" stroke="{INK}" stroke-width="2"/>')
        body.append(f'<text x="{lx:.1f}" y="{ROW1 - 42}" font-size="14" '
                    f'font-weight="700" text-anchor="middle" fill="{INK}">'
                    f'{limit} min limit</text>')
        body += row(ROW1, done1, fl["seconds"], right_min,
                    f"Practiced on this paper, {items} items", OLIVE)
        body += row(ROW2, done2, fs["seconds"], wrong_min,
                    f"Practiced on the shorter {fs['total']} item paper", TEAL,
                    f"{over:.0f} minutes over")
        body.append(f'<use href="#ftr" y="{H - 92}"/>')
        return body

    frames, durations = [], []
    for i in range(MOVE):                       # the pace that fits, filling
        frames.append(scene(ease(i / (MOVE - 1)) * limit_frac, 0))
        durations.append(55)
    frames.append(scene(limit_frac, 0))         # hold on the honest rhythm
    durations.append(1200)
    for i in range(MOVE):                       # the practiced pace, overrunning
        frames.append(scene(limit_frac, ease(i / (MOVE - 1))))
        durations.append(55)
    frames.append(scene(limit_frac, 1.0))       # hold on the overrun
    durations.append(2200)
    return frames, durations
def stacked_svg(frames):
    """All frames in one tall SVG, one per band, for a single Chrome call."""
    total = H * len(frames)
    defs = (f'<defs><g id="ftr">{footer_at(PAD, W - PAD, 0, SOURCE_NOTE)}</g></defs>')
    bands = "".join(
        f'<g transform="translate(0,{i * H})">{"".join(f)}</g>'
        for i, f in enumerate(frames))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {W} {total}" width="{W}" height="{total}" '
            f'font-family="{FONT}">{defs}{bands}</svg>\n')


def rasterize(svg_text, frames_n):
    from PIL import Image
    chrome = find_chrome()
    if chrome is None:
        raise SystemExit("  no Chrome found. Set CHROME_PATH.")
    with tempfile.TemporaryDirectory() as tmp:
        svg_path = Path(tmp) / "frames.svg"
        png_path = Path(tmp) / "frames.png"
        svg_path.write_text(svg_text, encoding="utf-8")
        subprocess.run(
            [str(chrome), "--headless", "--disable-gpu", "--hide-scrollbars",
             f"--screenshot={png_path}", f"--window-size={W},{H * frames_n}",
             svg_path.as_uri()],
            capture_output=True, check=False)
        if not png_path.exists():
            raise SystemExit("  Chrome produced no screenshot")
        sheet = Image.open(png_path).convert("RGB")
        if sheet.height < H * frames_n:
            raise SystemExit(
                f"  Chrome returned {sheet.height}px for {H * frames_n}px of "
                f"frames; lower the frame count or frame height")
        return [sheet.crop((0, i * H, W, (i + 1) * H)) for i in range(frames_n)]


def write_gif(path, images, durations):
    from PIL import Image
    # An adaptive palette per GIF keeps the coral and olive true; the artwork
    # uses few enough colors that 128 is plenty and keeps the file small.
    quantized = [im.quantize(colors=128, method=Image.MEDIANCUT) for im in images]
    quantized[0].save(path, save_all=True, append_images=quantized[1:],
                      duration=durations, loop=0, optimize=True, disposal=2)


GIFS = {
    "gif-revision-developer-foundations": lambda: revision_gif("developer-foundations"),
    "gif-revision-architect-professional": lambda: revision_gif("architect-professional"),
    "gif-domain-weights": weights_tour_gif,
    "gif-pacing": pacing_gif,
}


def fingerprint():
    """A hash of the frames themselves, not of the files that produced them.

    The first version of this hashed the source files, which made the guard
    both too strict and useless in CI: editing an unrelated sentence in
    build_comparison.py changed the hash, and the only way to clear it was a
    Chrome render the runner cannot do. Hashing the generated SVG instead is
    exact and needs no browser. If a weight moves in a guide, or a label or a
    color changes, the SVG changes and this changes with it; if nothing that
    reaches a pixel changed, it does not.
    """
    import hashlib
    h = hashlib.sha256()
    for name, build in GIFS.items():
        frames, durations = build()
        h.update(name.encode())
        h.update(stacked_svg(frames).encode())
        h.update(repr(durations).encode())
    return h.hexdigest()


STAMP = ASSETS / "gif-manifest.json"


def main():
    check = "--check" in sys.argv
    want = fingerprint()

    if check:
        problems = []
        for name in GIFS:
            p = ASSETS / f"{name}.gif"
            if not p.exists():
                problems.append(f"{name}.gif: missing")
        have = json.loads(STAMP.read_text(encoding="utf-8"))["fingerprint"] \
            if STAMP.exists() else None
        if have != want:
            problems.append("the GIFs were built from different sources than "
                            "the ones on disk now")
        for p in problems:
            print(f"  FAIL  {p}")
        if problems:
            print(f"\n  {len(problems)} problem(s). Run build_gifs.py to rebuild.")
            return 1
        print(f"  all {len(GIFS)} GIFs match their sources")
        return 0

    for name, build in GIFS.items():
        frames, durations = build()
        assert len(frames) == len(durations), f"{name}: frame and duration mismatch"
        images = rasterize(stacked_svg(frames), len(frames))
        out = ASSETS / f"{name}.gif"
        write_gif(out, images, durations)
        print(f"  {out.name}: {len(frames)} frames, "
              f"{out.stat().st_size // 1024} KB")

    STAMP.write_text(json.dumps({"fingerprint": want}, indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    record_build("gifs", [Path(__file__),
                          Path(__file__).with_name("build_images.py"),
                          Path(__file__).with_name("build_comparison.py")])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
