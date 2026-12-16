#!/usr/bin/env python3
"""Render the profile README's animated SVG cards into cards/.

    python .github/scripts/render_cards.py            # animated cards  -> cards/
    STATIC=1 python .github/scripts/render_cards.py   # final frame only -> cards-static/

Both runs also write preview.html next to the cards: open it in a browser to see the
stack as the README lays it out (STATIC=1 is the one to screenshot).

GitHub shows these through <img>, which allows no scripts and no external requests. So
every card is self-contained: one inline <style> block of CSS keyframes, a few SMIL
<animate> elements, and its fonts subset with pyftsubset to the glyphs it uses and
embedded as base64 WOFF. The cards on the first screen play top to bottom on load. The ones
below it start at once: browsers hold an off-screen image's clock until it is scrolled into
view, so a longer delay there would show an empty card. Under prefers-reduced-motion every animation is switched off
and the card shows its final frame.

Colours and type follow mohitsagar11.github.io (see DESIGN.md in that repo): warm black,
bone text, one terminal-amber accent; Archivo Black at 62% width for display, Archivo
for body, JetBrains Mono for labels. Font sources live in .github/cards/.

The words are in cards_content.py, the hero's ring in cards_ring.py, and the palette, fonts
and Card class in cards_kit.py. Contribution data comes from data/contributions.json,
written daily by .github/scripts/contribution-scan.js. Only dependency: fonttools.
"""

from __future__ import annotations

import json
import random
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from cards_content import BUILDS, HEADLINE, LINKS, NAME, PROJECTS, ROLE, SKILLS, STATUS, Build, Link, Project
from cards_kit import (AMBER, BODY, BONE, CANVAS, DIM, DISPLAY, EXPO, LINE, MONO, MUTED, PAD, ROOT, STATIC, SURFACE,
                       TRACK, WIDE, Card, Face, esc, mix, rise_words)
from cards_ring import Square, draw_ring

DATA_FILE = ROOT / "data" / "contributions.json"
OUT = ROOT / ("cards-static" if STATIC else "cards")
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")


# ── Contribution data ────────────────────────────────────────────────────────
@dataclass(frozen=True)
class Day:
    day: date
    count: int
    level: int


def load_days(path: Path) -> tuple[int, tuple[Day, ...]]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        sys.exit(f"Cannot read {path}: {error}")
    entries = raw.get("days") if isinstance(raw, dict) else None
    if not isinstance(entries, list) or not entries:
        sys.exit(f"{path} has no 'days' list")
    days = []
    for entry in entries:
        try:
            day = Day(date.fromisoformat(entry["date"]), int(entry["count"]), int(entry["level"]))
        except (KeyError, TypeError, ValueError) as error:
            sys.exit(f"{path}: bad day entry {entry!r} ({error})")
        if day.count < 0 or not 0 <= day.level <= 4:
            sys.exit(f"{path}: out-of-range day entry {entry!r}")
        days.append(day)
    days.sort(key=lambda d: d.day)
    total = raw.get("total")
    return (total if isinstance(total, int) else sum(d.count for d in days)), tuple(days)


def streaks(days: tuple[Day, ...]) -> tuple[int, int]:
    longest = run = 0
    for d in days:
        run = run + 1 if d.count else 0
        longest = max(longest, run)
    # Today can still be empty when the job runs; that doesn't end the streak yet.
    counted = days if days[-1].count else days[:-1]
    current = 0
    for d in reversed(counted):
        if not d.count:
            break
        current += 1
    return current, longest


def by_month(days: tuple[Day, ...], months: int = 12) -> list[tuple[date, int]]:
    totals: dict[date, int] = {}
    for d in days:
        key = d.day.replace(day=1)
        totals[key] = totals.get(key, 0) + d.count
    return sorted(totals.items())[-months:]


def long_date(d: date) -> str:
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def plural(n: int, word: str) -> str:
    return word if n == 1 else word + "s"


# ── Hero ─────────────────────────────────────────────────────────────────────
def stars(card: Card, avoid: tuple[float, float, float, float] | None) -> None:
    """A sparse field of dim points, the site's starfield. A few twinkle."""
    rng = random.Random(11)   # fixed seed: the same sky on every render
    dots = []
    while len(dots) < 28:
        x, y = rng.uniform(20, card.width - 20), rng.uniform(18, card.height - 18)
        if avoid and avoid[0] - 12 < x < avoid[2] + 12 and avoid[1] - 12 < y < avoid[3] + 12:
            continue
        r, alpha = rng.uniform(0.5, 1.15), rng.uniform(0.12, 0.42)
        twinkle = "" if STATIC or len(dots) % 5 else (
            f' style="animation:twinkle {rng.uniform(3, 6):.1f}s ease-in-out {rng.uniform(0, 3):.1f}s infinite"')
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{BONE}" opacity="{alpha:.2f}"{twinkle}/>')
    card.add(f'<g{card.mv("fade", 0.1, 2.0, "ease-out")}>{"".join(dots)}</g>')


def status_line(card: Card, x: float, base: float, offset: float) -> None:
    cx, cy = x + 4, base - 4.5
    ring = "" if STATIC else (
        f'<g class="smil"><circle cx="{cx}" cy="{cy}" r="4" fill="none" stroke="{AMBER}" stroke-width="1.5" opacity="0">'
        f'<animate attributeName="r" values="4;11" dur="2.4s" begin="{card.at(offset + 0.4)}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values=".55;0" dur="2.4s" begin="{card.at(offset + 0.4)}s" repeatCount="indefinite"/>'
        f"</circle></g>")
    card.add(f'<g{card.mv("up", offset)}>{ring}<circle cx="{cx}" cy="{cy}" r="4" fill="{AMBER}"/>'
             f'{card.text(x + 18, base, STATUS, "fb", 15, MUTED)}</g>')


def hero() -> Card:
    """The portfolio's opening screen: headline on the left, the cache ring on the right."""
    headline = " ".join(text for text, _ in HEADLINE)
    card = Card("hero", WIDE, 424, f"{NAME}, {ROLE}. {headline} {STATUS}. Beside it, a consistent-hash ring "
                "of three cache nodes: when one goes down, only its keys move.")
    ring = Square(WIDE - 30 - 372, 12, 372)
    room = ring.x + 6 - PAD
    card.frame()
    stars(card, (ring.x, ring.y, ring.x + ring.side, ring.y + ring.side))
    draw_ring(card, ring)

    size = min(DISPLAY.fit(text.upper(), 84, room) for text, _ in HEADLINE)
    step = size * 0.89
    cap = DISPLAY.cap * size
    block = 10 + 26 + cap + step * (len(HEADLINE) - 1) + 46
    label_y = (card.height - block) / 2 + 10
    card.add(card.label(PAD, label_y, f"{NAME} — {ROLE}", size=12, attrs=card.mv("up", 0.05)))
    for i, (text, fill) in enumerate(HEADLINE):
        rise_words(card, [(word, fill) for word in text.upper().split()], PAD, label_y + 26 + cap + i * step, size,
                   0.15 + i * 0.1)
    status_line(card, PAD, label_y + block - 10, 0.95)
    return card


# ── Link tiles: three across, each an <img> at 32.5% of the README column ────
def arrow(card: Card, x: float, y: float, s: float, offset: float) -> str:
    """↗ drawn as a path, so it needs no glyph and can draw itself in."""
    style = "" if STATIC else (f' stroke-dasharray="1" style="animation:draw .6s {EXPO} '
                               f'{card.at(offset)}s both"')
    return (f'<path d="M{x},{y + s} L{x + s},{y} M{x + s * 0.3},{y} H{x + s} V{y + s * 0.7}" '
            f'pathLength="1" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round"{style}/>')


def tile(link: Link, number: int) -> Card:
    width = round(WIDE * 0.325)
    card = Card(f"link-{link.slug}", width, 128, f"{link.title}: {link.value}", 0.43 + number * 0.12)
    card.frame()
    card.add(card.label(20, 32, f"{number:02d} / {link.kind}", size=11, attrs=card.mv("up", 0.1)))
    card.add(arrow(card, width - 34, 20, 13, 0.5))
    size = DISPLAY.fit(link.title.upper(), 46, width - 40)
    rise_words(card, [(link.title.upper(), BONE)], 20, 84, size, 0.15)
    value_size = MONO.fit(link.value, 11.5, width - 40)
    card.add(card.text(20, 108, link.value, "fm", value_size, MUTED, attrs=card.mv("up", 0.35)))
    return card


# ── Contributions per month, with streak, active days and busiest day ────────
def bar_path(x: float, y: float, w: float, h: float, r: float = 3) -> str:
    """A bar with only its top corners rounded."""
    r = min(r, h / 2, w / 2)
    return (f"M{x:.1f},{y + h:.1f}V{y + r:.1f}Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f}"
            f"H{x + w - r:.1f}Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f}V{y + h:.1f}Z")


def month_bars(card: Card, months: list[tuple[date, int]], today: date,
               box: tuple[float, float, float, float]) -> None:
    left, top, right, base = box
    slot = (right - left) / len(months)
    bar_w = min(28, slot * 0.62)
    peak = max(count for _, count in months) or 1
    soft = mix(AMBER, CANVAS, 0.34)
    card.add(f'<line x1="{left}" y1="{base + 0.5}" x2="{right}" y2="{base + 0.5}" stroke="{LINE}"/>')
    for i, (month, count) in enumerate(months):
        x = left + slot * i + (slot - bar_w) / 2
        cx = x + bar_w / 2
        h = max(2.0, (base - top) * count / peak)
        is_peak = count == peak
        fill = AMBER if is_peak else (soft if count else LINE)
        at = 0.25 + i * 0.07
        card.add(f'<path class="ab" d="{bar_path(x, base - h, bar_w, h)}" fill="{fill}"{card.mv("grow", at, 1.0)}/>')
        card.add(card.text(cx, base - h - 8, str(count), "fm", 10.5, AMBER if is_peak else MUTED,
                           anchor="middle", attrs=card.mv("up", at + 0.45, 0.6)))
        card.add(card.label(cx, base + 20, MONTHS[month.month - 1], size=10, anchor="middle",
                            attrs=card.mv("fade", at, 0.6)))
        if (month.year, month.month) == (today.year, today.month):
            card.add(card.text(cx, base + 34, "to date", "fm", 9.5, MUTED, anchor="middle",
                               attrs=card.mv("fade", at, 0.6)))


def stat(card: Card, x: float, base: float, value: int, unit: str, label: str, offset: float) -> None:
    number = f"{value:,}"
    size = 46
    unit_x = x + DISPLAY.width(number, size) + 8
    card.add(f'<g{card.mv("up", offset)}>'
             f'{card.text(x, base, number, "fd", size, AMBER)}'
             f'{card.text(unit_x, base, unit, "fm", 12, MUTED)}'
             f'{card.label(x, base + 21, label, size=10.5)}</g>')


def month_span(months: list[tuple[date, int]]) -> str:
    first, last = months[0][0], months[-1][0]
    return f"{MONTHS[first.month - 1]} {first.year} — {MONTHS[last.month - 1]} {last.year}"


def monthly(days: tuple[Day, ...]) -> Card:
    months = by_month(days)
    current, longest = streaks(days)
    active = sum(1 for d in days if d.count)
    busiest = max(days, key=lambda d: (d.count, d.day))
    span = month_span(months)
    alt = (f"Contributions per month, {span}: "
           + ", ".join(f"{MONTHS[m.month - 1].title()} {c}" for m, c in months)
           + f". Current streak {current} {plural(current, 'day')}, longest {longest}. "
           f"{active} active days in the last {len(days)}. Busiest day {long_date(busiest.day)}, "
           f"{busiest.count} contributions.")
    card = Card("monthly", WIDE, 322, alt, 1.05)
    card.frame()
    split = 604
    card.add(card.label(PAD, 54, "Contributions per month", size=12, attrs=card.mv("up", 0.05)))
    card.add(card.label(split - 44, 54, span, size=10.5, anchor="end", attrs=card.mv("up", 0.1)))
    month_bars(card, months, days[-1].day, (PAD, 96, split - 44, 254))
    card.add(f'<line x1="{split}" y1="40" x2="{split}" y2="{card.height - 40}" stroke="{LINE}"'
             f'{card.mv("fade", 0.2)}/>')
    sx = split + 36
    card.add(card.label(sx, 54, "The last year", size=12, attrs=card.mv("up", 0.1)))
    stat(card, sx, 118, current, plural(current, "day"), f"Current streak · best {longest}", 0.5)
    stat(card, sx, 192, active, plural(active, "day"), f"Active · of the last {len(days)}", 0.62)
    stat(card, sx, 266, busiest.count, plural(busiest.count, "contribution"),
         f"Busiest day · {long_date(busiest.day)}", 0.74)
    return card


# ── Contribution graph, in amber ─────────────────────────────────────────────
CELL, PITCH = 11, 14
LEVELS = (mix(BONE, CANVAS, 0.06), mix(AMBER, CANVAS, 0.24), mix(AMBER, CANVAS, 0.44),
          mix(AMBER, CANVAS, 0.7), AMBER)


def grid_position(first: date, d: date) -> tuple[int, int]:
    """(column, row) in a Sunday-first week grid, as GitHub draws it."""
    first_sunday = first.toordinal() - (first.weekday() + 1) % 7
    return (d.toordinal() - first_sunday) // 7, (d.weekday() + 1) % 7


def graph_labels(card: Card, days: tuple[Day, ...], gx: float, gy: float) -> None:
    last_month, last_col = None, -9
    for d in days:
        if d.day.month == last_month:
            continue
        last_month = d.day.month
        col, _ = grid_position(days[0].day, d.day)
        if col - last_col < 3:   # a partial first week would crowd the next label
            continue
        last_col = col
        card.add(card.label(gx + col * PITCH, gy - 10, MONTHS[d.day.month - 1], size=10,
                            attrs=card.mv("fade", 0.2 + col * 0.012, 0.5)))
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        card.add(card.label(gx - 10, gy + row * PITCH + 9, name, size=10, anchor="end",
                            attrs=card.mv("fade", 0.2, 0.5)))


def graph_legend(card: Card, right: float, y: float, offset: float) -> None:
    parts = [card.label(right, y, "more", size=10, anchor="end")]
    x = right - MONO.width("MORE", 10, TRACK) - 8 - CELL
    for fill in reversed(LEVELS):
        parts.append(f'<rect x="{x:.1f}" y="{y - 9.5}" width="{CELL}" height="{CELL}" rx="2.5" fill="{fill}"/>')
        x -= PITCH
    parts.append(card.label(x + PITCH - 8, y, "less", size=10, anchor="end"))
    card.add(f'<g{card.mv("fade", offset, 0.6)}>{"".join(parts)}</g>')


def graph_cells(card: Card, days: tuple[Day, ...], gx: float, gy: float, cols: int) -> None:
    """Cells pop in column by column, left to right."""
    cells = []
    for d in days:
        col, row = grid_position(days[0].day, d.day)
        cells.append(f'<rect class="a cell c{col}" x="{gx + col * PITCH}" y="{gy + row * PITCH}" '
                     f'width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[d.level]}"/>')
    card.add(f"<g>{''.join(cells)}</g>")
    card.keyframes(f".cell{{animation:pop .5s {EXPO} both}}")
    for col in range(cols):
        card.keyframes(f".cell.c{col}{{animation-delay:{card.at(0.3 + col * 0.022)}s}}")


def graph(total: int, days: tuple[Day, ...]) -> Card:
    cols = grid_position(days[0].day, days[-1].day)[0] + 1
    grid_w = cols * PITCH - (PITCH - CELL)
    gx, gy = round((WIDE - grid_w) / 2 + 12), 84
    bottom = gy + 7 * PITCH - (PITCH - CELL)
    busiest = max(days, key=lambda d: (d.count, d.day))
    span = f"{long_date(days[0].day)} — {long_date(days[-1].day)}"
    card = Card("graph", WIDE, bottom + 62,
                f"Contribution graph, {span}: {total:,} contributions. "
                f"Busiest day {long_date(busiest.day)} with {busiest.count}.", 1.7)
    card.frame()
    right = gx + grid_w
    card.add(card.label(gx, 46, "Contribution graph", size=12, attrs=card.mv("up", 0.05)))
    tail = "contributions in the last year"
    number_x = right - MONO.width(tail.upper(), 10.5, TRACK) - 10
    card.add(f'<g{card.mv("up", 0.1)}>{card.label(right, 46, tail, size=10.5, anchor="end")}'
             f'{card.text(number_x, 47, f"{total:,}", "fd", 30, AMBER, anchor="end")}</g>')
    graph_labels(card, days, gx, gy)
    graph_cells(card, days, gx, gy, cols)

    # Outline the busiest day once the sweep has passed it: the same day the chart card names.
    col, row = grid_position(days[0].day, busiest.day)
    ring_at = 0.3 + cols * 0.022 + 0.3
    card.add(f'<rect class="a" x="{gx + col * PITCH - 2.5}" y="{gy + row * PITCH - 2.5}" width="{CELL + 5}" '
             f'height="{CELL + 5}" rx="4" fill="none" stroke="{BONE}" stroke-width="1.2"'
             f'{card.mv("pop", ring_at, 0.6)}/>')

    foot = bottom + 34
    note = f"outlined: busiest day, {busiest.count}"
    card.add(f'<g{card.mv("fade", ring_at, 0.6)}>{card.label(gx, foot, span, size=10)}'
             f'{card.label(gx + MONO.width(span.upper(), 10, TRACK) + 22, foot, note, size=10)}</g>')
    graph_legend(card, right, foot, ring_at)
    return card


# ── Projects: summary on the left, the portfolio's architecture view on the right ──
PANEL_W, STAGE_NAME, STAGE_NOTE, NOTE_LINE = 344, 14, 12.5, 16
PILL_H, PILL_GAP = 26, 6


def wrap(face: Face, text: str, size: float, room: float) -> list[str]:
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if current and face.width(trial, size) > room:
            lines.append(current)
            current = word
        else:
            current = trial
    return lines + ([current] if current else [])


def pill_rows(tags: tuple[str, ...], room: float) -> list[list[tuple[str, float]]]:
    """Tags packed into rows that fit `room`; each tag paired with its pill width."""
    rows: list[list[tuple[str, float]]] = [[]]
    used = 0.0
    for tag in tags:
        w = MONO.width(tag, 11) + 18
        if rows[-1] and used + PILL_GAP + w > room:
            rows.append([])
            used = 0.0
        used += (PILL_GAP if rows[-1] else 0) + w
        rows[-1].append((tag, w))
    return rows


def pills(card: Card, rows: list[list[tuple[str, float]]], x0: float, y0: float, offset: float) -> None:
    i = 0
    for r, row in enumerate(rows):
        x, y = x0, y0 + r * (PILL_H + PILL_GAP)
        for tag, w in row:
            card.add(f'<g{card.mv("up", offset + i * 0.05, 0.7)}>'
                     f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{PILL_H}" rx="{PILL_H / 2}" '
                     f'fill="none" stroke="{LINE}"/>'
                     f'{card.text(x + 9, y + 17.5, tag, "fm", 11, MUTED)}</g>')
            x += w + PILL_GAP
            i += 1


def stage_rows(project: Project) -> tuple[list[tuple[float, str, list[str]]], float]:
    """Each stage as (y of its name, name, wrapped note), and the height they take."""
    rows, y = [], 0.0
    for name, note in project.stages:
        lines = wrap(BODY, note, STAGE_NOTE, PANEL_W - 64)
        rows.append((y, name, lines))
        y += 40 + (len(lines) - 1) * NOTE_LINE
    return rows, y


def architecture(card: Card, project: Project, x: float, y: float, h: float, offset: float) -> None:
    rows, used = stage_rows(project)
    top = y + 50 + (h - 50 - used) / 2
    card.add(f'<g{card.mv("up", offset)}><rect x="{x}" y="{y}" width="{PANEL_W}" height="{h}" rx="10" '
             f'fill="{SURFACE}" stroke="{LINE}"/>{card.label(x + 20, y + 27, "Architecture", size=10.5)}'
             f'<line x1="{x}" y1="{y + 42.5}" x2="{x + PANEL_W}" y2="{y + 42.5}" stroke="{LINE}"/></g>')
    cx, first, last = x + 25, top + 9, top + rows[-1][0] + 9
    card.add(f'<line x1="{cx}" y1="{first}" x2="{cx}" y2="{last}" stroke="{AMBER}" stroke-opacity=".5" '
             f'pathLength="1" stroke-dasharray="1"{card.mv("draw", offset + 0.4, 1.4)}/>')
    for i, (dy, name, note) in enumerate(rows):
        at = offset + 0.4 + i * 0.12
        card.add(f'<circle class="a" cx="{cx}" cy="{top + dy + 9}" r="5" fill="{AMBER}" stroke="{SURFACE}" '
                 f'stroke-width="2"{card.mv("pop", at, 0.6)}/>')
        lines = "".join(card.text(x + 44, top + dy + 31 + k * NOTE_LINE, line, "fb", STAGE_NOTE, MUTED)
                        for k, line in enumerate(note))
        card.add(f'<g{card.mv("up", at)}>{card.text(x + 44, top + dy + 14, name, "fb", STAGE_NAME, BONE)}{lines}</g>')
    if not STATIC:   # work moving through the system, for visitors who scroll down after the entrance
        begin = card.at(offset + 2)
        card.add(f'<g class="smil"><circle cx="{cx}" cy="{first}" r="2.5" fill="{BONE}" opacity="0">'
                 f'<animate attributeName="cy" values="{first};{last};{last}" keyTimes="0;.7;1" begin="{begin}s" '
                 f'dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0" '
                 f'keyTimes="0;.04;.66;.7;1" begin="{begin}s" dur="5s" repeatCount="indefinite"/></circle></g>')


def project_card(project: Project, number: int) -> Card:
    panel_x = WIDE - 32 - PANEL_W
    room = panel_x - 40 - PAD
    name_size = DISPLAY.fit(project.title.upper(), 68, room)
    summary = wrap(BODY, project.summary, 16, room)
    rows = pill_rows(project.tags, room)
    name_h = DISPLAY.cap * name_size
    block = 10 + 24 + name_h + 38 + (len(summary) - 1) * 25 + 24 + len(rows) * (PILL_H + PILL_GAP) - PILL_GAP
    panel_h = max(stage_rows(project)[1] + 74, block)
    height = round(panel_h + 64)

    card = Card(f"repo-{project.slug}", WIDE, height, f"{project.title}. {project.summary} "
                f"Built with {', '.join(project.tags)}. Architecture: "
                + "; ".join(f"{name}, {note}" for name, note in project.stages) + ".")
    card.frame()
    label_y = (height - block) / 2 + 10
    name_y = label_y + 24 + name_h
    summary_y = name_y + 38
    card.add(card.label(PAD, label_y, f"{number:02d} / {project.kicker}", size=11.5, attrs=card.mv("up", 0.05)))
    rise_words(card, [(word, BONE) for word in project.title.upper().split()], PAD, name_y, name_size, 0.12)
    for i, text in enumerate(summary):
        card.add(card.text(PAD, summary_y + i * 25, text, "fb", 16, BONE, attrs=card.mv("up", 0.35 + i * 0.07)))
    pills(card, rows, PAD, summary_y + (len(summary) - 1) * 25 + 24, 0.4 + len(summary) * 0.07)
    architecture(card, project, panel_x, 32, panel_h, 0.3)
    return card


# ── Built from scratch: two across, each an <img> at 49% of the README column ─
def build_tile(build: Build, number: int) -> Card:
    width = round(WIDE * 0.49)
    card = Card(f"build-{build.slug}", width, 146, f"{build.title}: {build.note}. {build.language}.",
                number * 0.08)
    card.frame()
    card.add(card.label(26, 38, build.language, size=12, fill=AMBER, attrs=card.mv("up", 0.1)))
    card.add(arrow(card, width - 42, 25, 14, 0.5))
    size = DISPLAY.fit(build.title.upper(), 44, width - 52)
    rise_words(card, [(word, BONE) for word in build.title.upper().split()], 26, 90, size, 0.15)
    card.add(card.text(26, 119, build.note, "fb", 16, MUTED, attrs=card.mv("up", 0.35)))
    return card


# ── Skills, each with where it was used ──────────────────────────────────────
SKILL_ROW = 33


def skill_group(card: Card, name: str, skills: tuple[tuple[str, str], ...], x: float, y: float, w: float,
                offset: float) -> None:
    card.add(card.label(x, y, name, size=12, attrs=card.mv("up", offset)))
    card.add(f'<line x1="{x}" y1="{y + 14.5}" x2="{x + w}" y2="{y + 14.5}" stroke="{LINE}"{card.mv("fade", offset)}/>')
    for i, (skill, used_in) in enumerate(skills):
        base = y + 14 + (i + 1) * SKILL_ROW
        card.add(f'<g{card.mv("up", offset + 0.08 + i * 0.05)}>{card.text(x, base - 11, skill, "fb", 16, BONE)}'
                 f'{card.text(x + w, base - 11, used_in, "fm", 11.5, MUTED, anchor="end")}'
                 f'<line x1="{x}" y1="{base + 0.5}" x2="{x + w}" y2="{base + 0.5}" stroke="{LINE}"/></g>')


def skills_card() -> Card:
    gap = 56
    w = (WIDE - 2 * PAD - gap) / 2
    pairs = [SKILLS[i:i + 2] for i in range(0, len(SKILLS), 2)]
    heights = [14 + max(len(skills) for _, skills in pair) * SKILL_ROW for pair in pairs]
    top = 168
    height = round(top + sum(heights) + 50 * (len(pairs) - 1) + PAD)
    card = Card("skills", WIDE, height, "Skills, and where each was used. " + " ".join(
        f"{name}: " + "; ".join(f"{skill} ({used_in})" for skill, used_in in skills) + "." for name, skills in SKILLS))
    card.frame()
    card.add(card.label(PAD, 58, "What I use, and where", size=12, attrs=card.mv("up", 0.05)))
    rise_words(card, [("SKILLS,", BONE), ("IN", DIM), ("USE", DIM)], PAD, 122, 64, 0.12)
    y = top
    for r, pair in enumerate(pairs):
        for c, (name, skills) in enumerate(pair):
            skill_group(card, name, skills, PAD + c * (w + gap), y, w, 0.3 + r * 0.25 + c * 0.1)
        y += heights[r] + 50
    return card


# ── Output ───────────────────────────────────────────────────────────────────
def preview_html(cards: dict[str, Card]) -> str:
    """The cards stacked the way the README stacks them, at GitHub's column width."""
    def img(slug: str, width: str = "100%") -> str:
        return f'<img src="{slug}.svg" width="{width}" alt="{esc(cards[slug].alt)}">'

    tiles = " ".join(img(f"link-{link.slug}", "32.5%") for link in LINKS)
    projects = "\n".join(f"<p>{img(f'repo-{project.slug}')}</p>" for project in PROJECTS)
    build_rows = "\n".join("<p>" + " ".join(img(f"build-{build.slug}", "49%") for build in BUILDS[i:i + 2]) + "</p>"
                           for i in range(0, len(BUILDS), 2))
    mode = "final frame (STATIC=1)" if STATIC else "animated — reload to replay"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Profile cards preview</title>
<style>
body{{margin:0;background:#0d1117;color:#8b949e;font:14px/1.5 system-ui,sans-serif}}
main{{max-width:830px;margin:32px auto;padding:0 16px}}
p{{margin:0 0 12px;text-align:center}} img{{max-width:100%;vertical-align:top}}
h2{{color:#e6edf3;font-size:20px;border-bottom:1px solid #30363d;padding-bottom:6px;margin:40px 0 16px}}
</style></head><body><main>
<p style="text-align:left">Preview: {mode}</p>
<p>{img("hero")}</p>
<p>{tiles}</p>
<p>{img("monthly")}</p>
<p>{img("graph")}</p>
<h2>Build Spotlight</h2>
{projects}
<h2>Built from scratch</h2>
{build_rows}
<p>{img("skills")}</p>
</main></body></html>
"""


def build_all() -> dict[str, Card]:
    total, days = load_days(DATA_FILE)
    cards = [hero(), *(tile(link, i) for i, link in enumerate(LINKS, 1)), monthly(days), graph(total, days),
             *(project_card(project, i) for i, project in enumerate(PROJECTS, 1)),
             *(build_tile(build, i) for i, build in enumerate(BUILDS)), skills_card()]
    return {card.slug: card for card in cards}


def main() -> None:
    cards = build_all()
    OUT.mkdir(exist_ok=True)
    for slug, card in cards.items():
        svg = card.render()
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
        print(f"{OUT.name}/{slug}.svg  {len(svg.encode()) / 1024:6.1f} KB")
    (OUT / "preview.html").write_text(preview_html(cards), encoding="utf-8")
    print(f"{OUT.name}/preview.html")


if __name__ == "__main__":
    main()
