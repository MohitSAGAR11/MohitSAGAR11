"""The portfolio hero's consistent-hash ring, as a looping SVG.

Same FNV-1a hash, virtual-node ids and seed keys as src/lib/typeahead/ on the website, so
every key sits where it does there. Once per cycle Redis-B goes down, only its keys move to
the next node clockwise, and then it comes back.
"""

from __future__ import annotations

import math
from bisect import bisect_left
from dataclasses import dataclass

from cards_kit import AMBER, BONE, CANVAS, DIM, LINE, MERGED, MUTED, STATIC, Card

VIRTUAL_NODES = 150
HASH_SPACE = 2 ** 32
NODES = ("Redis-A", "Redis-B", "Redis-C")
NODE_COLOR = {"Redis-A": BONE, "Redis-B": AMBER, "Redis-C": MUTED}
FAILING = "Redis-B"
SEED_KEYS = tuple("""
react redis kafka postgres java javascript typescript docker backend frontend
api cache database server search queue stream latency cluster shard
replica hash ring node vector embedding agent model prompt token neural
machine learning algorithm compiler linux git deploy testing debug async
thread mutex memory graph tree index query schema json http tcp socket
proxy cloud lambda rust ruby swift angular vue svelte terminal shell
bash regex parser recursion binary integer string array pointer stack heap
rate limiter system design distributed consistent hashing autocomplete retrieval
ranking review bug patch merge commit branch release version python
""".split())

# Fractions of the ring's square, from ring-geometry.ts.
RING_RADIUS, HUB_OFFSET, HUB_SIZE = 0.42, 0.235, 0.088
STRAND_BEND = 0.4
DEAD = "#3b3833"

CYCLE, BEGIN = 12, 2.2            # seconds per loop, and when the first one starts
DOWN, UP, MOVE = 0.34, 0.80, 0.08  # fractions of a cycle
PULSE_KEYS = ("redis", "commit", "react", "cache")

Point = tuple[float, float]


def hash_key(key: str) -> int:
    value = 2166136261
    for ch in key:
        value = ((value ^ ord(ch)) * 16777619) % HASH_SPACE
    return value


def create_ring(nodes: tuple[str, ...]) -> list[tuple[int, str]]:
    return sorted((hash_key(f"{node}#{i}"), node) for node in nodes for i in range(VIRTUAL_NODES))


def owner_of(ring: list[tuple[int, str]], key: str) -> str:
    """The first virtual node clockwise from the key."""
    return ring[bisect_left(ring, (hash_key(key), "")) % len(ring)][1]


def owners(nodes: tuple[str, ...]) -> dict[str, str]:
    ring = create_ring(nodes)
    return {key: owner_of(ring, key) for key in SEED_KEYS}


@dataclass(frozen=True)
class Square:
    x: float
    y: float
    side: float

    def at(self, turn: float, radius: float) -> Point:
        angle = turn * math.tau - math.pi / 2
        return (self.x + self.side * (0.5 + math.cos(angle) * radius),
                self.y + self.side * (0.5 + math.sin(angle) * radius))

    def hub(self, node: str) -> Point:
        return self.at(NODES.index(node) / len(NODES), HUB_OFFSET)

    def strand(self, key: str, node: str) -> str:
        """The curve from a key on the ring to its node, pulled towards the centre."""
        (x0, y0), (x1, y1) = self.at(hash_key(key) / HASH_SPACE, RING_RADIUS - 0.012), self.hub(node)
        cx, cy = self.at(0, 0)
        bx = (x0 + x1) / 2 + (cx - (x0 + x1) / 2) * STRAND_BEND
        by = (y0 + y1) / 2 + (cy - (y0 + y1) / 2) * STRAND_BEND
        return f"M{x0:.1f},{y0:.1f}Q{bx:.1f},{by:.1f} {x1:.1f},{y1:.1f}"


def ticks(box: Square, node: str, length: float, colour: str) -> str:
    """One short mark per virtual node, around the outside of the ring."""
    marks = []
    for position, owner in create_ring(NODES):
        if owner == node:
            (x0, y0), (x1, y1) = (box.at(position / HASH_SPACE, r) for r in (RING_RADIUS, RING_RADIUS + length))
            marks.append(f"M{x0:.1f},{y0:.1f}L{x1:.1f},{y1:.1f}")
    return f'<path d="{"".join(marks)}" stroke="{colour}" fill="none"/>'


def swap(up: str, down: str) -> str:
    """Two drawings in one place: `up` while the node is alive, `down` while it isn't.
    Without motion only `up` shows."""
    return f'<g class="up">{up}</g><g class="down" opacity="0">{down}</g>'


def swap_css() -> str:
    a, b = DOWN * 100, UP * 100
    return (f"@keyframes isup{{0%,{a}%{{opacity:1}}{a + 1}%,{b}%{{opacity:0}}{b + 1}%,100%{{opacity:1}}}}"
            f"@keyframes isdown{{0%,{a}%{{opacity:0}}{a + 1}%,{b}%{{opacity:1}}{b + 1}%,100%{{opacity:0}}}}"
            f".up{{animation:isup {CYCLE}s linear {BEGIN}s infinite}}"
            f".down{{animation:isdown {CYCLE}s linear {BEGIN}s infinite}}")


def there_and_back(attribute: str, home: str, away: str, delay: float) -> str:
    """SMIL: `home`, then `away` while the node is down, then `home` again."""
    times = (0, DOWN + delay, DOWN + delay + MOVE, UP + delay, UP + delay + MOVE, 1)
    ease = ";".join(["0 0 1 1", ".16 1 .3 1"] * 2 + ["0 0 1 1"])
    return (f'<animate attributeName="{attribute}" values="{";".join((home, home, away, away, home, home))}" '
            f'keyTimes="{";".join(f"{t:.3f}" for t in times)}" calcMode="spline" keySplines="{ease}" '
            f'begin="{BEGIN}s" dur="{CYCLE}s" repeatCount="indefinite"/>')


def strands(box: Square) -> str:
    before = owners(NODES)
    after = owners(tuple(n for n in NODES if n != FAILING))
    steady, still, moving = [], [], []
    for i, key in enumerate(SEED_KEYS):
        x, y = box.at(hash_key(key) / HASH_SPACE, RING_RADIUS - 0.012)
        home, away = before[key], after[key]
        colour, path = NODE_COLOR[home], box.strand(key, home)
        line = f'<path d="{path}" stroke="{colour}" stroke-opacity=".42" fill="none"/>'
        dot = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{colour}"/>'
        if home != FAILING:
            steady.append(line + dot)
            continue
        still.append(line + dot)
        delay = (i % 8) * 0.004
        recolour = {a: there_and_back(a, colour, NODE_COLOR[away], delay) for a in ("stroke", "fill")}
        moving.append(line.replace("/>", f'>{there_and_back("d", path, box.strand(key, away), delay)}'
                                         f'{recolour["stroke"]}</path>')
                      + dot.replace("/>", f'>{recolour["fill"]}</circle>'))
    if STATIC:
        return "".join(steady + still)
    return f'{"".join(steady)}<g class="still">{"".join(still)}</g><g class="smil">{"".join(moving)}</g>'


def pulses(box: Square) -> str:
    """Requests travelling from a key to its node, for nodes that stay up."""
    if STATIC:
        return ""
    home = owners(NODES)
    dots = []
    for i, key in enumerate(k for k in PULSE_KEYS if home[k] != FAILING):
        timing = f'begin="{BEGIN + i * 0.9:.1f}s" dur="3.6s" repeatCount="indefinite"'
        dots.append(f'<circle r="3" fill="{MERGED}" opacity="0">'
                    f'<animateMotion path="{box.strand(key, home[key])}" keyPoints="0;1;1" keyTimes="0;.3;1" '
                    f'calcMode="linear" {timing}/>'
                    f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.26;.3;1" {timing}/></circle>')
    return f'<g class="smil">{"".join(dots)}</g>'


def hub(card: Card, box: Square, node: str, count: int, colour: str, *, alive: bool = True) -> str:
    x, y = box.hub(node)
    dash = "" if alive else ' stroke-dasharray="4 4"'
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{box.side * HUB_SIZE:.1f}" fill="{CANVAS}" '
            f'stroke="{colour}" stroke-width="1.6"{dash}/>'
            + card.text(x, y - 9, node, "fm", 9.5, colour if alive else MUTED, anchor="middle")
            + card.text(x, y + 15, str(count), "fd", 27, BONE if alive else DIM, anchor="middle"))


def hubs(card: Card, box: Square) -> str:
    before = list(owners(NODES).values())
    after = list(owners(tuple(n for n in NODES if n != FAILING)).values())
    return "".join(
        swap(hub(card, box, node, before.count(node), NODE_COLOR[node]),
             hub(card, box, node, after.count(node), NODE_COLOR[node] if node != FAILING else DIM,
                 alive=node != FAILING))
        for node in NODES)


def postgres(card: Card, box: Square) -> str:
    x, y = box.at(0, 0)
    return (f'<rect x="{x - 33:.1f}" y="{y - 11:.1f}" width="66" height="22" rx="6" fill="{CANVAS}" stroke="{LINE}"/>'
            + card.text(x, y + 3.5, "Postgres", "fm", 10, BONE, anchor="middle"))


def draw_ring(card: Card, box: Square) -> None:
    total = len(SEED_KEYS)
    moved = list(owners(NODES).values()).count(FAILING)
    card.keyframes(swap_css())
    rim = "".join(ticks(box, node, 0.026, NODE_COLOR[node]) for node in NODES if node != FAILING)
    failing_rim = swap(ticks(box, FAILING, 0.026, NODE_COLOR[FAILING]), ticks(box, FAILING, 0.010, DEAD))
    card.add(f'<g{card.mv("fade", 0.3, 1.4, "ease-out")}>{strands(box)}{rim}{failing_rim}{pulses(box)}'
             f'{postgres(card, box)}{hubs(card, box)}</g>')

    cx, base = box.x + box.side / 2, box.y + box.side + 12
    caption = swap(card.text(cx, base, f"3 cache nodes up, {total} keys", "fm", 11.5, MUTED, anchor="middle"),
                   card.text(cx, base, f"{FAILING} is down: {moved} of {total} keys moved", "fm", 11.5, AMBER,
                             anchor="middle"))
    card.add(f'<g{card.mv("fade", 0.9)}>{caption}</g>')
