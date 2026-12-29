"""Gentle falling leaves and a simple flashcard flip. Flip is CSS, leaves use a short script."""
import uuid

import streamlit as st

STYLE = """<style>
[class*="st-key-card_back"] button[kind], [class*="st-key-card_front"][class*="_flip_"] button[kind] {
  animation:turn .55s ease;}
@keyframes turn {from {transform:perspective(900px) rotateY(-90deg);}
  to {transform:perspective(900px) rotateY(0);}}
@media (prefers-reduced-motion:reduce) {
  [class*="st-key-card_"] button[kind] {animation:none !important;}}
</style>"""


def trigger():
    """Call only after something has succeeded."""
    st.session_state.leaves = True


SCRIPT = """<script>
(() => {  /* run NONCE */
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  document.querySelectorAll(".falling-leaves").forEach(e => e.remove());
  const layer = document.createElement("div");
  layer.className = "falling-leaves";
  layer.style.cssText = "position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:999999";
  document.body.appendChild(layer);
  const colors = ["#2f7d5b", "#008F72", "#5fae8b", "#8fb996", "#d8b45a", "#e6cc80"];
  const count = window.innerWidth < 640 ? 45 : 90;
  const rand = (a, b) => a + Math.random() * (b - a);
  for (let i = 0; i < count; i++) {
    const leaf = document.createElement("span");
    const size = rand(11, 22);
    /* one slot per leaf, so the whole width is covered evenly */
    leaf.style.cssText = `position:absolute;top:-30px;left:${(i + Math.random()) * 100 / count}%;` +
      `width:${size}px;height:${size}px;border-radius:100% 0 100% 0;opacity:0;` +
      `background:${colors[Math.floor(Math.random() * colors.length)]}`;
    layer.appendChild(leaf);
    const sway = rand(20, 60) * (Math.random() < .5 ? -1 : 1);
    const turn = rand(-220, 220);
    const fall = window.innerHeight * rand(.75, 1.1);
    const step = (x, y, r, opacity) =>
      ({transform: `translate(${x}px,${y}px) rotate(${r}deg)`, opacity});
    leaf.animate(
      [step(0, 0, 0, 0), step(sway, fall * .3, turn * .35, .85),
       step(-sway * .6, fall * .65, turn * .7, .8), step(sway * .4, fall, turn, 0)],
      {duration: rand(2600, 3200), delay: rand(0, 800), easing: "linear", fill: "both"});
  }
  setTimeout(() => layer.remove(), 4000);
})();
</script>"""


def play():
    """Drop leaves once across the whole screen, then remove them after 4 seconds."""
    if st.session_state.pop("leaves", False):
        st.html(SCRIPT.replace("NONCE", uuid.uuid4().hex), unsafe_allow_javascript=True)
