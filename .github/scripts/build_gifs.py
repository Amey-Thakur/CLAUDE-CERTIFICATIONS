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
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_comparison import domains, facts, DISPLAY, ORDER  # noqa: E402
from build_images import (brand_kicker, ASSETS, BODY, CARD, CORAL, FONT,  # noqa: E402
                          INK, MUTED, OLIVE, PAPER, REPO, RULE, TEAL,
                          claude_symbol, esc, find_chrome, footer_at,
                          record_build)

W, H = 1000, 640
PAD = 70

#: Frames held at each end so a looping GIF reads as a before and an after
#: rather than as a pulse. The eye needs about a second on each state.
#: Every GIF is derived from the guide PDFs, so they carry the same
#: sourcing line the cards and cheat sheets do.
SOURCE_NOTE = "Facts drawn from the official Anthropic exam guides"

#: For frames that also state something the guides do not. Only the Associate
#: replacement grammar needs it: the guides publish both blueprints and map
#: neither onto the other, so "renamed", "removed" and the 5/1/1 split are all
#: read from archive/2026-11-edition/README.md. A frame making that claim
#: under the line above would put this repository's reading in Anthropic's
#: mouth.
ARCHIVE_NOTE = ("Weights from the official exam guides; domain fates from "
                "this repository's archive")

HOLD = 14
MOVE = 30
#: Frames an annotation takes to appear. Nothing in these GIFs pops into
#: existence: a label that arrives in one frame reads as a glitch at 25fps.
FADE = 8

#: Chrome silently returns a short screenshot past a few tens of thousands of
#: pixels, so the stacked sheet is cut into pieces no taller than this. The
#: guard in rasterize() catches a truncation; this stops it happening.
MAX_SHEET = 15000


def ease(t):
    """Smootherstep: zero first AND second derivative at both ends.

    The usual smoothstep, 3t^2-2t^3, still arrives with visible velocity. At
    16 frames that was hidden by the frame rate. At 30 it reads as a small
    bump as each bar stops, so the gentler curve is worth the two extra terms.
    """
    return t * t * t * (t * (t * 6 - 15) + 10)


def fade_in(i, n=FADE):
    """Opacity for something appearing i frames ago."""
    return min(1.0, max(0.0, (i + 1) / n))


def clamp01(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


METRICS = ASSETS / "text-metrics.json"
_METRICS = None

#: Character advances for the first font in the stack, recorded once rather
#: than measured at build time. The layout has to come out identical here and
#: on the Linux runner, which has no Segoe UI: CI builds no GIF, but it does
#: rebuild every frame in order to fingerprint it, so geometry that read a
#: local font file would make --check fail there with nothing wrong. Summing
#: per-character advances ignores kerning, which for the 47 domain names the
#: guides publish costs at most 0.03px at 15px, against a 20px gutter.
#:
#:     py .github/scripts/build_gifs.py --measure      # on a machine with the font


def metrics():
    global _METRICS  # noqa: PLW0603
    if _METRICS is None:
        if not METRICS.exists():
            raise SystemExit(
                f"  {METRICS.name} is missing. Run:\n"
                f"    py .github/scripts/build_gifs.py --measure")
        _METRICS = json.loads(METRICS.read_text(encoding="utf-8"))
    return _METRICS


def text_width(s, size, bold=False):
    """How wide a string will be drawn, from the recorded advances."""
    m = metrics()
    table = m["bold" if bold else "regular"]
    missing = sorted({c for c in s if c not in table})
    if missing:
        raise SystemExit(
            f"  no recorded width for {missing}: the guides have introduced a "
            f"character that has never been measured. Run:\n"
            f"    py .github/scripts/build_gifs.py --measure")
    return sum(table[c] for c in s) * size / m["size"]


def measure():
    """Record the advances, on a machine that has the font."""
    from PIL import ImageFont
    out = {"font": "Segoe UI", "size": 1000, "regular": {}, "bold": {}}
    for key, filename in (("regular", "segoeui.ttf"), ("bold", "segoeuib.ttf")):
        font = ImageFont.truetype(f"C:/Windows/Fonts/{filename}", out["size"])
        # Beyond ASCII: the minus and dashes the figures use, and the middle
        # dot that separates the clauses on the still cards and in the GIFs.
        for ch in ([chr(c) for c in range(32, 127)]
                   + list("\u2212\u2013\u2014\u00b7\u2022\u00d7\u2019")):
            out[key][ch] = round(font.getlength(ch), 2)
    METRICS.write_text(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8", newline="\n")
    print(f"  {METRICS.name}: {len(out['regular'])} characters, two weights")
    return 0


#: Gaps around the derived label column and the readout that rides the bar.
LABEL_SIZE = 15
LABEL_GUTTER = 20
VALUE_SIZE = 15
VALUE_GAP = 12
TRACK_TOP = 226
ROW_H = 40
BAR_H = 11


def chart_layout(names, value_room=None, size=LABEL_SIZE):
    """Where the label column ends and the bar track runs.

    Neither number is chosen. Ten of the 47 domain names the guides publish
    are wider than the 300px column this used to hard-code, and the widest, at
    407px, reached 37px past the start of its own bar: on the exams carrying
    those names every frame was drawn with the label lying across the bar. The
    column is now the longest label in this particular chart, and the bars
    take whatever is left over.
    """
    label_w = max((text_width(n, size) for n in names), default=0.0)
    if value_room is None:
        value_room = VALUE_GAP + text_width("100.0%", VALUE_SIZE, bold=True) + 8
    track_x = PAD + label_w + LABEL_GUTTER
    maxw = (W - PAD) - value_room - track_x
    assert maxw >= 170, (
        f"the longest label needs {label_w:.0f}px and leaves {maxw:.0f}px of "
        f"bar; this chart does not fit a {W}px frame at {size}px")
    return track_x, maxw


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


def gridlines(track_x, maxw, scale, y0, rows_n, row_h):
    """Ten-point ticks behind the bars, so a length reads as a quantity.

    Without them a bar is only comparable to the bars beside it. With them a
    viewer can see that a bar crossed 20% on its way down to 10%, which is the
    whole subject of these GIFs.
    """
    out, step = [], 10
    bottom = y0 + (rows_n - 1) * row_h + BAR_H
    while step < scale:
        x = track_x + maxw * step / scale
        out.append(f'<line x1="{x:.1f}" y1="{y0 - 14}" x2="{x:.1f}" '
                   f'y2="{bottom:.0f}" stroke="{RULE}" stroke-width="1" '
                   f'opacity="0.55"/>')
        out.append(f'<text x="{x:.1f}" y="{y0 - 22}" font-size="11" '
                   f'text-anchor="middle" fill="{MUTED}" opacity="0.8">'
                   f'{step}%</text>')
        step += 10
    return out


def weight_rows(rows, track_x, maxw, y0=TRACK_TOP, row_h=ROW_H, alpha=1.0,
                scale=None, ghost=None, decimals=None, reveal=None):
    """One labeled bar per domain. rows is (name, weight, color, extra).

    The label is right-aligned to the start of the track, which puts a clean
    edge down the chart and, more to the point, cannot run over the bar: the
    column is sized to the longest name by chart_layout.

    The readout rides the bar's leading edge rather than sitting in a fixed
    column. A number pinned to the right of the frame while the bar grows
    towards it reads as a caption; a number carried by the bar reads as a
    meter, which is what these frames are of.

    decimals fixes the digit count. Left alone the readout alternated between
    "20%" and "19.4%" depending on where the interpolation happened to land,
    and a number whose width changes between frames reads as being retyped
    rather than as climbing. Callers animating a change hold one decimal for
    every moving frame and snap to the guide's own formatting on the last.

    ghost maps a row index to (weight, opacity): a hollow outline left where
    the bar started, which says "was 33.1%" in the space the bar already
    occupies. The text version of it used to be set 24px past the frame.

    reveal gives each row an entrance, 0 to 1. Rows arriving in sequence let
    the eye start at the top of the chart while the bottom is still settling,
    instead of asking it to take in eight bars in one frame.

    extra may be a string or a (string, opacity) pair, so an annotation can
    arrive over several frames instead of between two of them.
    """
    out = []
    if scale is None:
        top = max((w for _, w, _, _ in rows), default=1)
        scale = max(top, 22)
    out.append(f'<g opacity="{alpha:.3f}">' if alpha < 1 else "<g>")
    out += gridlines(track_x, maxw, scale, y0, len(rows), row_h)
    for i, (name, weight, color, extra) in enumerate(rows):
        shown_at = 1.0 if reveal is None else reveal[i]
        if shown_at <= 0.004:
            continue
        y = y0 + i * row_h
        extra, extra_op = extra if isinstance(extra, tuple) else (extra, 1.0)
        length = max(4.0, maxw * weight / scale)
        # The row rises the last few pixels into place as it fades up, so an
        # arriving row reads as settling rather than as being switched on.
        lift = (1.0 - shown_at) * 12
        out.append(f'<g opacity="{shown_at:.3f}" '
                   f'transform="translate(0,{lift:.1f})">'
                   if shown_at < 1 else "<g>")
        out.append(f'<text x="{track_x - LABEL_GUTTER:.1f}" y="{y + 5}" '
                   f'font-size="{LABEL_SIZE}" text-anchor="end" '
                   f'fill="{BODY}">{esc(name)}</text>')
        out.append(f'<rect x="{track_x:.1f}" y="{y - 9}" width="{maxw:.1f}" '
                   f'height="{BAR_H + 3}" rx="{(BAR_H + 3) / 2:.1f}" '
                   f'fill="{CARD}" stroke="{RULE}"/>')
        if ghost is not None and i in ghost:
            gw, gop = ghost[i]
            gl = max(4.0, maxw * gw / scale)
            if gop > 0.01:
                out.append(f'<rect x="{track_x:.1f}" y="{y - 9}" '
                           f'width="{gl:.1f}" height="{BAR_H + 3}" '
                           f'rx="{(BAR_H + 3) / 2:.1f}" fill="none" '
                           f'stroke="{MUTED}" stroke-width="1.2" '
                           f'stroke-dasharray="3 3" '
                           f'opacity="{gop:.3f}"/>')
        out.append(f'<rect x="{track_x:.1f}" y="{y - 9}" width="{length:.1f}" '
                   f'height="{BAR_H + 3}" rx="{(BAR_H + 3) / 2:.1f}" '
                   f'fill="{color}"/>')
        # A lighter sliver along the top edge. At this size it reads as the
        # bar having a surface rather than being a flat block.
        out.append(f'<rect x="{track_x + 2:.1f}" y="{y - 7.5}" '
                   f'width="{max(0.0, length - 4):.1f}" height="2.5" '
                   f'rx="1.25" fill="{PAPER}" opacity="0.28"/>')
        shown = (f"{weight:.{decimals}f}%" if decimals is not None
                 else f"{weight:g}%")
        out.append(f'<text x="{track_x + length + VALUE_GAP:.1f}" '
                   f'y="{y + 5}" font-size="{VALUE_SIZE}" font-weight="700" '
                   f'fill="{INK}">{shown}</text>')
        if extra and extra_op > 0.01:
            out.append(f'<text x="{W - PAD}" y="{y + 5}" font-size="13.5" '
                       f'text-anchor="end" fill="{CORAL}" font-weight="600" '
                       f'opacity="{extra_op:.3f}">{esc(extra)}</text>')
        out.append("</g>")
    out.append("</g>")
    return out


#: Fraction of the move by which each row lags the one above it. All eight
#: bars starting together reads as a bar chart being redrawn; a cascade reads
#: as a camera travelling down the chart, and it lets the eye follow one bar
#: at a time instead of being asked to watch eight at once.
STAGGER = 0.045
ENTER_STAGGER = 0.055
CHIP_STAGGER = 0.07

#: The beats of one exam, in frames and milliseconds.
#:
#: A GIF's frame durations are independent of its frame count, so reading time
#: is nearly free and only motion costs frames. The first cut of this missed
#: that: it spent eight frames holding at 70ms apiece, buying half a second of
#: reading for the price of eight frames, and then ran the move at 40ms, which
#: is faster than anyone can follow seven bars. Here a hold is ONE frame with
#: a long duration, which buys as much reading time as the chart needs for the
#: price of a single frame, and the saving is spent on the move instead.
ENTER_N, ENTER_MS = 14, 45
MOVE_N, MOVE_MS = 34, 55
SETTLE_N, SETTLE_MS = 10, 60
EXIT_N, EXIT_MS = 8, 45
READ_BEFORE_MS = 2600
READ_AFTER_MS = 3200


def beats(hold_before=READ_BEFORE_MS, hold_after=READ_AFTER_MS, exit_n=0):
    """One exam's frames as (phase, progress, duration)."""
    plan = [("enter", (i + 1) / ENTER_N, ENTER_MS) for i in range(ENTER_N)]
    plan.append(("before", 1.0, hold_before))
    plan += [("move", i / (MOVE_N - 1), MOVE_MS) for i in range(MOVE_N)]
    plan += [("settle", (i + 1) / SETTLE_N, SETTLE_MS) for i in range(SETTLE_N)]
    plan.append(("after", 1.0, hold_after))
    plan += [("exit", (i + 1) / exit_n, EXIT_MS) for i in range(exit_n)]
    return plan


def phase_state(phase, p):
    """(entrance, move progress, annotation arrival, whole-content opacity)."""
    enter = p if phase == "enter" else 1.0
    u = p if phase == "move" else (0.0 if phase in ("enter", "before") else 1.0)
    tail = p if phase == "settle" else (0.0 if phase in
                                        ("enter", "before", "move") else 1.0)
    shot = (1.0 - p) if phase == "exit" else 1.0
    return enter, u, tail, shot


def cascade(progress, i, n, lag):
    """Row i's own progress when the rows are staggered by lag."""
    return ease(clamp01((progress - i * lag) / max(0.05, 1.0 - lag * (n - 1))))


def scrubber(u, accent=CORAL):
    """A hairline under the heading rule, filling as the move runs.

    It gives the animation a visible beginning and end, so a viewer arriving
    mid-loop can tell whether what they are looking at has finished moving.
    """
    if u <= 0.001:
        return []
    return [f'<rect x="{PAD}" y="185" width="{(W - 2 * PAD) * u:.1f}" '
            f'height="2.5" rx="1.25" fill="{accent}" opacity="0.9"/>']


def chrome(kicker, accent=CORAL):
    """The parts that never change: band, mark, kicker.

    Held outside the fades so that across the reel the frame itself never
    blinks. Only what is inside it changes, which is what makes one exam
    giving way to the next read as a continuous piece rather than as a cut.
    """
    return [
        f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
        f'<rect width="{W}" height="8" fill="{accent}"/>',
        claude_symbol(PAD, 46, 0.46),
        f'<text x="{PAD + 56}" y="{64}" font-size="14" font-weight="700" '
        f'letter-spacing="1.4" fill="{accent}">{esc(brand_kicker(kicker))}</text>',
    ]


def heading(title, note):
    """The title block, which does fade: it belongs to one exam, not the reel.

    The width check is here because the thing it catches is invisible until
    someone looks at a rendered frame: SVG text does not wrap and does not
    complain, it simply runs off the edge of the picture. The Associate note
    overflowed by 67px and nothing said so.
    """
    for text, size, bold, what in ((title, 32, True, "title"),
                                   (note, 16, False, "note")):
        width = text_width(text, size, bold=bold)
        assert width <= W - 2 * PAD, (
            f"this {what} is {width:.0f}px wide and the frame allows "
            f"{W - 2 * PAD}px; shorten it: {text}")
    return [
        f'<text x="{PAD}" y="{128}" font-size="32" font-weight="700" '
        f'fill="{INK}">{esc(title)}</text>',
        f'<text x="{PAD}" y="{160}" font-size="16" fill="{MUTED}">{esc(note)}</text>',
        f'<line x1="{PAD}" y1="186" x2="{W - PAD}" y2="186" stroke="{RULE}"/>',
    ]


def fading(inner, opacity):
    """Wrap a frame's changing content so a whole exam can dissolve away."""
    if opacity >= 0.999:
        return inner
    return [f'<g opacity="{opacity:.3f}">'] + inner + ["</g>"]


def state_labels(u, tail):
    """The before and after dates, cross-fading in the top corner."""
    out = []
    for text, op, fill in (
            ("Until 6 December 2026", 1.0 - min(1.0, u * 2.2), MUTED),
            ("From 7 December 2026", tail, CORAL)):
        if op > 0.01:
            out.append(f'<text x="{W - PAD}" y="{64}" font-size="14" '
                       f'font-weight="700" text-anchor="end" '
                       f'opacity="{op:.3f}" fill="{fill}">{esc(text)}</text>')
    return out


def delta_chip(w_old, w_new):
    """How far this domain moved, in the paper's own units."""
    d = w_new - w_old
    sign = "+" if d > 0 else "\u2212"
    return f"{sign}{abs(d):.1f} pts"


def revision_gif(slug, exit_n=0, hold_before=READ_BEFORE_MS,
                 hold_after=READ_AFTER_MS, footer="ftr"):
    """Weights travelling from the November blueprint to the current one.

    Only built for an exam whose domains survived the revision, which
    maps_one_to_one() decides from the guides. Associate Foundations went from
    seven domains to six and kept one name of seven, so animating bar i into
    bar i would assert a mapping the guides do not state; replacement_gif()
    shows that one as a replacement instead.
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

    # One scale for every frame. Left to the longest bar in the frame, the
    # chart rescales as that bar shortens, so on Developer Foundations every
    # other bar visibly GREW while its own number fell. The motion has to mean
    # one thing only.
    scale = max(max(old.values()), max(w for _, _, w in new), 22)
    widest = max(delta_chip(old[n], w) for n, _, w in new)
    room = (VALUE_GAP + text_width("100.0%", VALUE_SIZE, bold=True) + 14
            + text_width(widest, 13.5) + 8)
    track_x, maxw = chart_layout([name for _, name, _ in new], value_room=room)

    n_rows = len(new)
    frames, durations = [], []
    for phase, p, ms in beats(hold_before, hold_after, exit_n):
        enter, u, tail, shot = phase_state(phase, p)
        rows, ghost, reveal = [], {}, []
        for i, (n, name, w_new) in enumerate(new):
            w_old = old[n]
            t = cascade(u, i, n_rows, STAGGER)
            if n == mover[0]:
                color = CORAL
            elif abs(w_new - w_old) >= 3:
                color = TEAL
            else:
                color = OLIVE
            chip = ("" if abs(w_new - w_old) < 0.5 else
                    (delta_chip(w_old, w_new),
                     cascade(tail, i, n_rows, CHIP_STAGGER)))
            rows.append((name, w_old + (w_new - w_old) * t, color, chip))
            reveal.append(cascade(enter, i, n_rows, ENTER_STAGGER))
            # The outline fades as the chip arrives: once the move is named in
            # points, the mark showing where the bar started has done its job.
            if abs(w_new - w_old) >= 0.5:
                ghost[i] = (w_old, 0.75 * (1.0 - tail))

        inner = heading(
            f"{DISPLAY[slug]}: the blueprint moved",
            f"{mover[1]} went {direction} {factor:.1f}x, "
            f"{old[mover[0]]:g}% to {mover[2]:g}% of the paper.")
        inner += scrubber(u)
        # One decimal throughout the move, the guide's own formatting once it
        # has stopped: the digit count must not change between frames.
        inner += weight_rows(rows, track_x, maxw, scale=scale, ghost=ghost,
                             decimals=None if u >= 1.0 else 1, reveal=reveal)
        inner += state_labels(u, tail)

        body = chrome("December 2026 revision") + fading(inner, shot)
        body.append(f'<use href="#{footer}" y="{H - 92}"/>')
        frames.append(body)
        durations.append(ms)
    return frames, durations


def revised_slugs():
    """The exams whose blueprint was rewritten, from the mirrored editions."""
    return [s for s in ORDER if (ROOT / s / "exam-guide-2026-11.pdf").exists()]


def same_subject(name):
    """A domain name with its typography removed, for comparing two editions.

    The revision restyled names as well as renaming them, and the two must not
    be confused. Architect Professional rewrote every "&" as ", and", and
    Developer Foundations dropped the plural from "Tools and MCPs". Those are
    the same domains spelled differently, and comparing the strings as they
    stand calls all thirteen of them renames. Associate Foundations is the
    case this has to catch: "Product and Model Selection" became "Capability,
    Model, and Context Selection", which no normalizing makes equal.
    """
    s = name.lower().replace("&", "and")
    s = re.sub(r"[^a-z ]+", " ", s)
    s = re.sub(r"(\w)s\b", r"\1", s)
    return " ".join(s.split())


def maps_one_to_one(slug):
    """Whether the revision kept the same domains, however it spelled them.

    This decides which grammar an exam's GIF gets, and it is read off the two
    guides rather than decided here. Developer Foundations and Architect
    Professional kept all of their domains and moved only the weights, so a
    bar can travel from one to the other. Associate Foundations kept one
    subject out of seven.
    """
    old = {same_subject(name) for _, name, _ in domains(slug, revised=False)}
    return old == {same_subject(name) for _, name, _ in domains(slug)}


def archive_fates(slug):
    """What the archive says became of each domain of the old blueprint.

    Returns {old name: ("renamed"|"kept"|"removed")}, read from the table in
    archive/2026-11-edition/README.md. That table is this repository's own
    analysis rather than anything the guides state, which is exactly why it
    has to be read rather than restated: a GIF that hard-codes "one was
    removed" drifts silently the day someone revises the table, and a GIF
    that refuses to say anything contradicts a page two clicks away that
    says plenty.
    """
    text = (ROOT / "archive" / "2026-11-edition" / "README.md").read_text(
        encoding="utf-8")
    head = re.escape(DISPLAY[slug])
    section = re.search(rf"(?ms)^### {head}\n(.*?)(?=^### |\Z)", text)
    assert section, f"the archive has no section headed {DISPLAY[slug]}"
    fates = {}
    for name, _weight, fate in re.findall(
            r"(?m)^\| ([^|]+?) \| +(\d+)% \| (.+?) \|$", section.group(1)):
        if "**Removed." in fate:
            kind = "removed"
        elif "Kept its name" in fate:
            kind = "kept"
        elif fate.startswith("Renamed "):
            kind = "renamed"
        else:
            raise SystemExit(
                f"{slug}: the archive describes '{name}' as '{fate[:40]}...', "
                f"which is none of renamed, kept or removed. Teach this "
                f"function the new wording rather than letting the GIF guess.")
        fates[name.strip()] = kind
    assert fates, f"{slug}: the archive section has no domain table"
    return fates


def replacement_gif(slug, exit_n=0, hold_before=READ_BEFORE_MS,
                    hold_after=READ_AFTER_MS, footer="ftr-archive"):
    """A blueprint whose domains cannot be mapped across the revision.

    Associate Foundations went from seven domains to six, and exactly one
    name survived. Nothing in the guides says which old domain became which
    new one, and for most of them it is not clear that any did. Animating bar
    i into bar i would assert that mapping, so this does not: the old list
    dissolves away to the left and the new one arrives from the right, which
    reads as one list being replaced rather than as seven bars becoming six.
    """
    assert not maps_one_to_one(slug), (
        f"{slug}: names map one to one, so revision_gif can show the weights "
        f"travelling instead of replacing the list wholesale")
    old = domains(slug, revised=False)
    new = domains(slug)
    # Compared as subjects rather than as strings, so a restyled name is not
    # counted as a new domain. The names shown are each edition's own.
    old_by = {same_subject(name): name for _, name, _ in old}
    new_by = {same_subject(name): name for _, name, _ in new}
    kept = sorted(old_by[k] for k in old_by.keys() & new_by.keys())

    # The archive's reading of the same revision, cross-checked against the
    # guides. If the table ever stops reconciling with the two blueprints,
    # the build stops rather than animating a count nobody can source.
    fates = archive_fates(slug)
    assert set(fates) == {name for _, name, _ in old}, (
        f"{slug}: the archive table lists "
        f"{sorted(set(fates) ^ {name for _, name, _ in old})}, which the "
        f"November guide does not")
    tally = {k: sum(1 for v in fates.values() if v == k)
             for k in ("renamed", "kept", "removed")}
    assert tally["kept"] + tally["renamed"] == len(new), (
        f"{slug}: the archive accounts for "
        f"{tally['kept'] + tally['renamed']} surviving domains but the "
        f"current guide lists {len(new)}")
    assert sorted(kept) == sorted(n for n, v in fates.items() if v == "kept"), (
        f"{slug}: the guides and the archive disagree about which names "
        f"survived")
    dropped = [n for n, v in fates.items() if v == "removed"]

    # One scale across both lists, so a bar's length means the same thing
    # before and after. Without this the two are drawn to different scales and
    # the replacement looks like a change in magnitude.
    scale = max(max(w for _, _, w in old), max(w for _, _, w in new), 22)
    # A short directional push under a cross-dissolve. The first version slid
    # each list a full frame width, which left both hanging half off the edge
    # through the middle of the move: at any given frame the chart looked
    # broken rather than in transition.
    slide = 150
    out_end, in_start = 0.52, 0.44

    widest = max(text_width(s, 13.5) for s in ("name unchanged", "removed"))
    room = VALUE_GAP + text_width("100.0%", VALUE_SIZE, bold=True) + 14 + widest + 8
    track_x, maxw = chart_layout(
        [name for _, name, _ in old] + [name for _, name, _ in new],
        value_room=room)

    def listing(rows, dx, alpha, reveal=None):
        inner = weight_rows(rows, track_x, maxw, alpha=alpha, scale=scale,
                            reveal=reveal)
        return [f'<g transform="translate({dx:.1f},0)">'] + inner + ["</g>"]

    # Counted from the archive, not asserted here. An earlier version said
    # "6 removed", which was wrong in the direction that matters: compared as
    # subjects a rename looks exactly like a removal plus an addition, so six
    # old names being absent does not mean six subjects were dropped.
    note = (f"{len(old)} domains became {len(new)}: {tally['renamed']} "
            f"renamed with their scope redrawn, {tally['kept']} kept its "
            f"name, {tally['removed']} removed outright.")

    frames, durations = [], []
    for phase, p, ms in beats(hold_before, hold_after, exit_n):
        enter, u, tail, shot = phase_state(phase, p)
        # The dropped domain is named on the way out. The guides do not say
        # which one it was, but the archive does, and it is the single most
        # useful thing this frame can tell someone who studied the old
        # blueprint.
        before_rows = [
            (name, w, CORAL if name in dropped else OLIVE,
             ("removed", 1.0 - min(1.0, u * 2.2)) if name in dropped else "")
            for _, name, w in old]
        after_rows = [
            (name, w, TEAL if name in kept else OLIVE,
             ("name unchanged", tail) if name in kept else "")
            for _, name, w in new]
        reveal = [cascade(enter, i, len(old), ENTER_STAGGER)
                  for i in range(len(old))]

        inner = heading(f"{DISPLAY[slug]}: the blueprint was replaced", note)
        inner += scrubber(u)
        leaving = ease(clamp01(u / out_end))
        arriving = ease(clamp01((u - in_start) / (1.0 - in_start)))
        inner += listing(before_rows, -slide * leaving, 1.0 - leaving,
                         reveal=reveal)
        if arriving > 0.004:
            inner += listing(after_rows, slide * (1.0 - arriving), arriving)
        inner += state_labels(u, tail)

        body = chrome("December 2026 revision") + fading(inner, shot)
        body.append(f'<use href="#{footer}" y="{H - 92}"/>')
        frames.append(body)
        durations.append(ms)
    return frames, durations


def revision_frames(slug, **kw):
    """One revised exam, in whichever grammar its own guides justify."""
    build = revision_gif if maps_one_to_one(slug) else replacement_gif
    return build(slug, **kw)


def reel_title_card(slugs, exit_n=EXIT_N, footer="ftr"):
    """The reel opens by naming what is about to change."""
    lines = []
    for slug in slugs:
        old = {name: w for _, name, w in domains(slug, revised=False)}
        new = {name: w for _, name, w in domains(slug)}
        moved = max((abs(new[n] - old[n]) for n in old if n in new), default=0)
        lines.append((DISPLAY[slug], moved))

    frames, durations = [], []
    plan = ([("enter", (i + 1) / 10, ENTER_MS) for i in range(10)]
            + [("hold", 1.0, 3600)]
            + [("exit", (i + 1) / exit_n, EXIT_MS) for i in range(exit_n)])
    for phase, p, ms in plan:
        shot = (1.0 - p) if phase == "exit" else 1.0
        enter = p if phase == "enter" else 1.0
        inner = heading(
            "Three blueprints changed on 7 December 2026",
            "The weights moved, and on one exam the domains themselves were "
            "replaced. Each exam follows in turn.")
        y = 250
        for i, (name, moved) in enumerate(lines):
            r = cascade(enter, i, len(lines), 0.12)
            if r > 0.004:
                lift = (1.0 - r) * 12
                inner.append(f'<g opacity="{r:.3f}" '
                             f'transform="translate(0,{lift:.1f})">')
                inner.append(f'<circle cx="{PAD + 7}" cy="{y - 5}" r="5" '
                             f'fill="{CORAL}"/>')
                inner.append(f'<text x="{PAD + 26}" y="{y}" font-size="19" '
                             f'font-weight="600" fill="{INK}">'
                             f'{esc(name)}</text>')
                inner.append(f'<text x="{PAD + 26}" y="{y + 26}" '
                             f'font-size="14.5" fill="{MUTED}">largest single '
                             f'move: {moved:g} percentage points</text>')
                inner.append("</g>")
            y += 76
        body = chrome("December 2026 revision") + fading(inner, shot)
        body.append(f'<use href="#{footer}" y="{H - 92}"/>')
        frames.append(body)
        durations.append(ms)
    return frames, durations


def revision_reel_gif():
    """All three revised blueprints in one viewing.

    Each exam dissolves out and the next cascades in, with the band, the mark
    and the footer held constant across the whole reel, so the junctions read
    as one continuous piece rather than as three GIFs spliced together. The
    reads are a little shorter than in a single-exam GIF, where the viewer may
    have arrived mid-loop and has to orient from nothing.
    """
    slugs = revised_slugs()
    assert slugs, "no revised editions are mirrored, so there is no reel"
    # One footer for the whole reel. It contains the Associate segment, so
    # the reel as a whole does rest on the archive, and a credit line that
    # changed text between exams would read as a glitch in the one piece of
    # the frame that is meant to hold still.
    frames, durations = reel_title_card(slugs, footer="ftr-archive")
    for slug in slugs:
        f, d = revision_frames(slug, exit_n=EXIT_N, hold_before=2200,
                               hold_after=2800, footer="ftr-archive")
        frames += f
        durations += d
    return frames, durations


def weights_tour_gif():
    """Each current paper's weights in turn, for someone still choosing."""
    footer = "ftr"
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
        track_x, maxw = chart_layout([name for _, name, _ in doms])
        body += weight_rows(rows, track_x, maxw)
        body.append(f'<use href="#{footer}" y="{H - 92}"/>')
        frames.append(body)
        durations.append(2600)
    return frames, durations


def capped_segment(x0, right, y, h, fill):
    """The right-hand part of a rounded bar: square where it is cut.

    The overrun used to be painted as a plain rectangle, which squared off the
    rounded cap of the bar underneath it. Once the bar filled, the end of the
    lower track was visibly a hard corner while every other bar in the set was
    round. A segment of a rounded bar has to be square on the left, where it
    is cut by the limit mark and meets the color it interrupts, and follow
    the bar's own cap on the right.
    """
    r = h / 2
    cx, cy = right - r, y + r
    if x0 <= cx:
        d = (f"M{x0:.1f},{y:.1f} H{cx:.1f} "
             f"A{r:.1f},{r:.1f} 0 0 1 {cx:.1f},{y + h:.1f} "
             f"H{x0:.1f} Z")
    else:
        # The cut falls inside the cap, so what remains is a circular segment
        # rather than a rectangle with one rounded end.
        dx = min(r, x0 - cx)
        half = math.sqrt(max(0.0, r * r - dx * dx))
        d = (f"M{x0:.1f},{cy - half:.1f} "
             f"A{r:.1f},{r:.1f} 0 0 1 {x0:.1f},{cy + half:.1f} Z")
    return f'<path d="{d}" fill="{fill}"/>'


def pacing_gif():
    """Why the rhythm of a 60-item paper does not survive a 70-item one.

    Both rows share one scale: the track spans the slower pace's full duration,
    so the limit mark sits at the same x on each and the overrun is simply the
    part of the lower bar past it.
    """
    footer = "ftr"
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
            out.append(capped_segment(lx, right, y, bar_h, CORAL))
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
        body.append(f'<use href="#{footer}" y="{H - 92}"/>')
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
    # Both footers are defined whether or not a given GIF uses the second;
    # an unreferenced <g> in <defs> renders nothing and costs nothing.
    for note in (SOURCE_NOTE, ARCHIVE_NOTE):
        room = (W - PAD) - (PAD + 54 + text_width(REPO, 13.5)) - 24
        assert text_width(note, 12) <= room, (
            f"this footer note is {text_width(note, 12):.0f}px wide and would "
            f"run into the repository line, which leaves {room:.0f}px: {note}")
    defs = (f'<defs><g id="ftr">{footer_at(PAD, W - PAD, 0, SOURCE_NOTE)}</g>'
            f'<g id="ftr-archive">'
            f'{footer_at(PAD, W - PAD, 0, ARCHIVE_NOTE)}</g></defs>')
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


def rasterize_all(frames):
    """Rasterize any number of frames, in sheets Chrome will actually return.

    One sheet per GIF is the original design and stays the fast path: a
    single-exam GIF is 52 frames, which is one call. The combined reel is long
    enough that its sheet would be some 74,000px tall, and Chrome returns a
    short screenshot well before that without reporting an error. The guard in
    rasterize() turns that into a failure rather than a silently truncated
    GIF; this keeps every sheet under the ceiling so it does not arise.
    """
    per = max(1, MAX_SHEET // H)
    images = []
    for i in range(0, len(frames), per):
        batch = frames[i:i + per]
        images += rasterize(stacked_svg(batch), len(batch))
    return images


def write_gif(path, images, durations):
    from PIL import Image
    # An adaptive palette per GIF keeps the coral and olive true; the artwork
    # uses few enough colors that 128 is plenty and keeps the file small.
    quantized = [im.quantize(colors=128, method=Image.MEDIANCUT) for im in images]
    quantized[0].save(path, save_all=True, append_images=quantized[1:],
                      duration=durations, loop=0, optimize=True, disposal=2)


GIFS = {
    # One per revised exam, keyed off the mirrored editions rather than a
    # typed list, so mirroring a fourth revised guide adds its GIF by itself.
    **{f"gif-revision-{slug}": (lambda s=slug: revision_frames(s))
       for slug in revised_slugs()},
    "gif-revision-reel": revision_reel_gif,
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
    if "--measure" in sys.argv:
        return measure()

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
        images = rasterize_all(frames)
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
