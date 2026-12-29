"""CSS and SVG animations for Marginalia. No JavaScript or extra packages."""
import html
import random
import textwrap
import uuid

import streamlit as st

COLORS = ["#F76D83", "#B000A0", "#008F72", "#E8CF9A"]

STYLE = """<style>
.fx {position:fixed; inset:0; pointer-events:none; overflow:hidden; z-index:999999;}
.fx i {position:absolute; opacity:0; animation:drift 2.2s ease-out forwards;}
@keyframes drift {0% {opacity:0; transform:translate(0,0) scale(.3);}
  20% {opacity:1;} 100% {opacity:0; transform:translate(var(--x),var(--y)) rotate(260deg) scale(1);}}
[class*="st-key-card_"] button[kind] {animation:none !important;}
[class*="st-key-card_"][class*="_flip_"] button[kind] {animation:turn .65s cubic-bezier(.2,.8,.2,1) !important;}
[class*="st-key-card_"][class*="_next_"] button[kind] {animation:fromRight .45s ease-out !important;}
[class*="st-key-card_"][class*="_prev_"] button[kind] {animation:fromLeft .45s ease-out !important;}
[class*="st-key-card_"][class*="_flip_"] {position:relative;}
[class*="st-key-card_"][class*="_flip_"]::after {content:"✦  ·  ✧  ·  ✦"; position:absolute;
  left:0; right:0; top:14px; text-align:center; color:#B000A0; font-size:1.5rem;
  pointer-events:none; animation:twinkle 1.1s ease forwards;}
@keyframes turn {from {transform:perspective(900px) rotateY(-95deg);} to {transform:perspective(900px) rotateY(0);}}
@keyframes fromRight {from {opacity:0; transform:translateX(45px);} to {opacity:1; transform:none;}}
@keyframes fromLeft {from {opacity:0; transform:translateX(-45px);} to {opacity:1; transform:none;}}
@keyframes twinkle {0% {opacity:0; transform:scale(.6);} 40% {opacity:1;} 100% {opacity:0; transform:scale(1.25);}}
.map {overflow-x:auto; background:#fffafd; border:1px solid #B000A033; border-radius:18px;}
.map svg {width:100%; min-width:620px; display:block; font:13px sans-serif;}
.map.live path.link {stroke-dasharray:1; stroke-dashoffset:1; animation:grow .8s ease forwards;}
.map.live g.node {opacity:0; animation:appear .5s ease forwards;}
@keyframes grow {to {stroke-dashoffset:0;}}
@keyframes appear {to {opacity:1;}}
@media (prefers-reduced-motion: reduce) {
  .fx {display:none;}
  [class*="st-key-card_"] button[kind], .map.live g.node, .map.live path.link {
    animation:none !important; opacity:1; stroke-dashoffset:0;}
  [class*="st-key-card_"]::after {display:none;}}
</style>"""


def trigger(kind):
    """Call only after something has succeeded."""
    st.session_state.fx = kind


def play():
    """Show the pending effect once."""
    kind = st.session_state.pop("fx", None)
    if not kind:
        return
    nonce = uuid.uuid4().hex
    bits = []
    for _ in range(30):
        size, color = random.randint(8, 18), random.choice(COLORS)
        if kind == "petals":  # petal and leaf shapes, bursting from the middle
            left, top = 50, 55
            shape = f"border-radius:100% 0 100% 0;background:{color}"
        else:  # glowing particles
            left, top = random.randint(5, 95), random.randint(35, 95)
            shape = f"border-radius:50%;background:{color};box-shadow:0 0 14px {color}"
        x = random.randint(-45, 45) if kind == "petals" else random.randint(-8, 8)
        y = random.randint(-45, 40) if kind == "petals" else random.randint(-45, -10)
        bits.append(f'<i style="left:{left}%;top:{top}%;width:{size}px;height:{size}px;{shape};'
                    f'--x:{x}vw;--y:{y}vh;animation-delay:{random.random() * .35:.2f}s"></i>')
    st.html(f'<div class="fx" data-run="{nonce}">{"".join(bits)}</div>')


def _node(x, y, label, fill, width, delay):
    lines = textwrap.wrap(str(label), width // 8)[:2] or [""]
    if len(textwrap.wrap(str(label), width // 8)) > 2:
        lines[1] += "…"
    text = "".join(f'<text x="{x + width / 2}" y="{y + (4 if len(lines) == 1 else -3) + n * 15}" '
                   f'text-anchor="middle" fill="#2c1b35">{html.escape(t)}</text>'
                   for n, t in enumerate(lines))
    return (f'<g class="node" style="animation-delay:{delay:.2f}s"><title>{html.escape(str(label))}</title>'
            f'<rect x="{x}" y="{y - 20}" width="{width}" height="40" rx="14" fill="{fill}" '
            f'stroke="#6B0F2B55"/>{text}</g>')


def _line(x1, y1, x2, y2, color, delay, bend=None):
    mid = (x1 + x2) / 2 if bend is None else bend
    return (f'<path class="link" pathLength="1" style="animation-delay:{delay:.2f}s" fill="none" '
            f'stroke="{color}" stroke-width="2" d="M{x1} {y1} C{mid} {y1} {mid} {y2} {x2} {y2}"/>')


def _flower(x, y):
    petals = "".join(f'<ellipse cx="{x}" cy="{y - 8}" rx="4" ry="8" fill="#F76D8388" '
                     f'transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 72))
    leaf = f'<path d="M{x + 8} {y + 8}q18 -2 22 14q-18 3 -22 -14" fill="#008F7288"/>'
    return leaf + petals + f'<circle cx="{x}" cy="{y}" r="4" fill="#E8CF9A"/>'


def mind_map(data, animate):
    rows, y, edges, nodes, places = [], 55, [], [], {}
    for branch in data["branches"]:
        points = branch.get("points") or []
        ys = [y + i * 50 for i in range(max(len(points), 1))]
        rows.append((branch, points, ys, sum(ys) / len(ys)))
        y = ys[-1] + 66
    height, middle = y, (y - 11) / 2
    nodes.append(_node(20, middle, data["center"], "#f4daf1", 160, 0))
    for i, (branch, points, ys, by) in enumerate(rows):
        delay = .2 + i * .35
        places[branch["name"]] = by
        edges.append(_line(180, middle, 270, by, "#B000A0", delay))
        nodes.append(_node(270, by, branch["name"], "#fde0e5", 180, delay + .5))
        for point, py in zip(points, ys):
            edges.append(_line(450, by, 510, py, "#008F72", delay + .6))
            nodes.append(_node(510, py, point, "#d5f0e8", 240, delay + 1.1))
    for link in data.get("links", []):
        a, b = places.get(link.get("from")), places.get(link.get("to"))
        if a is not None and b is not None:
            edges.append(_line(270, a, 270, b, "#C9A24B", len(rows) * .35 + 1, bend=215))
    flowers = _flower(35, 30) + _flower(730, height - 25) + _flower(35, height - 30)
    st.html(f'<div class="map{" live" if animate else ""}" data-run="{uuid.uuid4().hex if animate else 0}">'
            f'<svg viewBox="0 0 770 {height}">{flowers}{"".join(edges)}{"".join(nodes)}</svg></div>')
