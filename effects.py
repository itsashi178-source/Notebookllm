"""Gentle falling leaves and a simple flashcard flip. CSS only."""
import random
import uuid

import streamlit as st

STYLE = """<style>
.leaves {position:fixed; inset:0; pointer-events:none; overflow:hidden; z-index:999999;}
.leaves i {position:absolute; top:-30px; opacity:0; border-radius:100% 0 100% 0;
  animation:fall 6s ease-in-out forwards;}
@keyframes fall {
  0% {opacity:0; transform:translate(0,0) rotate(0);} 12% {opacity:.75;}
  35% {transform:translate(8px,35vh) rotate(60deg);} 65% {transform:translate(-6px,65vh) rotate(-20deg);}
  80% {opacity:.7;} 100% {opacity:0; transform:translate(6px,103vh) rotate(80deg);}}
[class*="st-key-card_back"] button[kind], [class*="st-key-card_front"][class*="_flip_"] button[kind] {
  animation:turn .55s ease;}
@keyframes turn {from {transform:perspective(900px) rotateY(-90deg);}
  to {transform:perspective(900px) rotateY(0);}}
@media (max-width:640px) {.leaves i {scale:.6;}}
@media (prefers-reduced-motion:reduce) {
  .leaves {display:none;}
  [class*="st-key-card_"] button[kind] {animation:none !important;}}
</style>"""


def trigger():
    """Call only after something has succeeded."""
    st.session_state.leaves = True


def play():
    """Drop leaves once, only along the screen edges so text stays clear."""
    if not st.session_state.pop("leaves", False):
        return
    bits = []
    for n in range(14):
        edge = random.uniform(.2, 2.8) if n % 2 else random.uniform(95.5, 97.5)
        size = random.randint(11, 18)
        color = random.choice(["#008F72", "#5f9e78", "#8aab6f", "#b9a15b"])
        bits.append(f'<i style="left:{edge:.1f}%;width:{size}px;height:{size}px;background:{color};'
                    f'animation-delay:{random.uniform(0, 1.8):.2f}s"></i>')
    st.html(f'<div class="leaves" data-run="{uuid.uuid4().hex}">{"".join(bits)}</div>')
