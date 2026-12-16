"""Shared pieces of the profile cards: palette, fonts, and the self-contained SVG Card."""

from __future__ import annotations

import base64
import html
import os
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / ".github" / "cards"
STATIC = os.environ.get("STATIC") == "1"

# ── Palette: src/app/globals.css on the website ──────────────────────────────
CANVAS = "#0f0e0c"
SURFACE = "#1a1916"
LINE = "#2a2824"
BONE = "#ece8df"
MUTED = "#8f897e"
AMBER = "#ffb000"
DIM = "#6b665c"
MERGED = "#7ee787"

EXPO = "cubic-bezier(.16,1,.3,1)"   # GSAP expo.out, the site's reveal ease
PAD = 48
WIDE = 900                          # full-width cards; tiles are 32.5% of it


# ── Fonts: metrics for layout, pyftsubset for embedding ──────────────────────
class Face:
    def __init__(self, family: str, file: str, fallback: str, space: float | None = None):
        """`space` overrides the width of a word space, in em, where words are placed one by one."""
        self.family = family
        self.path = SRC / "fonts" / file
        self.fallback = fallback
        font = TTFont(self.path)
        self.cmap = font.getBestCmap()
        self.advance = font["hmtx"].metrics
        self.upm = font["head"].unitsPerEm
        self.space = space
        self.cap = font["OS/2"].sCapHeight / self.upm

    def width(self, text: str, size: float, track: float = 0.0) -> float:
        total = 0
        for ch in text:
            glyph = self.cmap.get(ord(ch))
            if glyph is None:
                sys.exit(f"{self.path.name} has no glyph for {ch!r} (U+{ord(ch):04X}) in {text!r}")
            total += self.space * self.upm if ch == " " and self.space else self.advance[glyph][0]
        return total * size / self.upm + track * size * len(text)

    def fit(self, text: str, largest: float, room: float, track: float = 0.0) -> float:
        """Largest size up to `largest` at which `text` fits in `room` px."""
        return min(largest, room / self.width(text, 1, track))

    def woff_base64(self, chars: set[str]) -> str:
        with tempfile.TemporaryDirectory() as tmp:
            text_file = Path(tmp) / "chars.txt"
            text_file.write_text("".join(sorted(chars)), encoding="utf-8")
            out = Path(tmp) / "font.woff"
            # Same arguments as the pyftsubset command line; this is its entry point.
            subset.main([str(self.path), f"--text-file={text_file}", "--flavor=woff",
                         "--layout-features=kern", "--no-hinting", f"--output-file={out}"])
            return base64.b64encode(out.read_bytes()).decode("ascii")


FACES = {
    "fd": Face("D", "Archivo-CondensedBlack.ttf", '"Arial Narrow",Impact,sans-serif',
               space=0.2),   # its own 0.11em space makes two words read as one
    "fb": Face("B", "Archivo-Regular.ttf", "system-ui,-apple-system,Segoe UI,sans-serif"),
    "fm": Face("M", "JetBrainsMono-Regular.ttf", "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"),
}
DISPLAY, BODY, MONO = FACES["fd"], FACES["fb"], FACES["fm"]
TRACK = 0.08   # the site's .label letter-spacing


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def mix(hex_a: str, hex_b: str, amount: float) -> str:
    """`amount` of colour a laid over colour b, as a solid hex."""
    a = [int(hex_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * amount + y * (1 - amount)):02x}" for x, y in zip(a, b))


# ── Card: collects markup, the glyphs each font needs, and the keyframes ─────
BASE_CSS = """
.a{transform-box:fill-box;transform-origin:50% 50%}
.ab{transform-box:fill-box;transform-origin:50% 100%}
@keyframes up{from{opacity:0;transform:translateY(10px)}}
@keyframes fade{from{opacity:0}}
@keyframes grow{from{transform:scaleY(0)}}
@keyframes pop{from{opacity:0;transform:scale(.2)}}
@keyframes draw{from{stroke-dashoffset:1}}
@keyframes twinkle{50%{opacity:.06}}
.still{display:none}
@media (prefers-reduced-motion:reduce){
*{animation:none!important}
.smil{display:none}
.still{display:inline}
}"""


@dataclass
class Card:
    slug: str
    width: float
    height: float
    alt: str
    start: float = 0.0   # seconds after load at which this card begins to play
    parts: list[str] = field(default_factory=list)
    defs: list[str] = field(default_factory=list)
    css: list[str] = field(default_factory=list)
    glyphs: dict[str, set[str]] = field(default_factory=dict)

    def add(self, *markup: str) -> None:
        self.parts.extend(markup)

    def at(self, offset: float) -> float:
        return round(self.start + offset, 3)

    def mv(self, name: str, offset: float, dur: float = 0.9, ease: str = EXPO) -> str:
        """Inline animation, `offset` seconds after this card starts. Nothing when STATIC."""
        if STATIC:
            return ""
        return f' style="animation:{name} {dur}s {ease} {self.at(offset)}s both"'

    def keyframes(self, rule: str) -> None:
        if not STATIC:
            self.css.append(rule)

    def text(self, x: float, y: float, s: str, font: str, size: float, fill: str, *,
             anchor: str = "start", track: float = 0.0, attrs: str = "") -> str:
        self.glyphs.setdefault(font, set()).update(s)
        spacing = f' letter-spacing="{track * size:.2f}"' if track else ""
        align = "" if anchor == "start" else f' text-anchor="{anchor}"'
        return (f'<text class="{font}" x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" '
                f'fill="{fill}"{spacing}{align}{attrs}>{esc(s)}</text>')

    def label(self, x: float, y: float, s: str, *, size: float = 11.5, fill: str = MUTED,
              anchor: str = "start", attrs: str = "") -> str:
        """Mono uppercase label, the site's .label style."""
        return self.text(x, y, s.upper(), "fm", size, fill, anchor=anchor, track=TRACK, attrs=attrs)

    def frame(self) -> None:
        self.add(f'<rect x=".5" y=".5" width="{self.width - 1}" height="{self.height - 1}" rx="14" '
                 f'fill="{CANVAS}" stroke="{LINE}"{self.mv("fade", 0, 0.5)}/>')

    def font_css(self) -> str:
        rules = []
        for key, chars in sorted(self.glyphs.items()):
            face = FACES[key]
            rules.append(f'@font-face{{font-family:{face.family};'
                         f'src:url(data:font/woff;base64,{face.woff_base64(chars)}) format("woff")}}')
            rules.append(f".{key}{{font-family:{face.family},{face.fallback}}}")
        return "\n".join(rules)

    def render(self) -> str:
        motion = "" if STATIC else BASE_CSS + "\n" + "\n".join(self.css)
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
                f'width="{self.width}" height="{self.height}" role="img" aria-label="{esc(self.alt)}">\n'
                f"<title>{esc(self.alt)}</title>\n<style>\n{self.font_css()}\n{motion}\n</style>\n"
                f"{defs}\n{body}\n</svg>\n")


def rise_words(card: Card, words: list[tuple[str, str]], x: float, base: float, size: float,
               offset: float, step: float = 0.06) -> float:
    """Display words that slide up out of a mask, the site's SplitHeading. Returns end x."""
    clip_id = f"rise{len(card.defs)}"
    top = base - DISPLAY.cap * size - 6
    total = sum(DISPLAY.width(w, size) for w, _ in words) + DISPLAY.width(" ", size) * (len(words) - 1)
    card.defs.append(f'<clipPath id="{clip_id}"><rect x="{x - 4}" y="{top:.1f}" '
                     f'width="{total + 8:.1f}" height="{base - top + 6:.1f}"/></clipPath>')
    card.keyframes(f"@keyframes {clip_id}{{from{{transform:translateY({size:.0f}px)}}}}")
    spans = []
    for i, (word, fill) in enumerate(words):
        spans.append(card.text(x, base, word, "fd", size, fill, attrs=card.mv(clip_id, offset + i * step, 1.0)))
        x += DISPLAY.width(word + " ", size)
    card.add(f'<g clip-path="url(#{clip_id})">{"".join(spans)}</g>')
    return x
