"""Slide 5: for causality only the sign of ds^2 matters, not length scales.

Clicks:
  1) first bullet
  2) second bullet
  3) third bullet
"""

from manim import *
from theme import *

TEXT_SCALE = 0.75


def line(*parts, highlight=()):
    """One line of text. `parts` are joined; parts whose index is in
    `highlight` are coloured with the accent colour."""
    t = Tex(*parts).scale(TEXT_SCALE)
    for i in highlight:
        t[i].set_color(ACCENT)
    return t


def bullet(*lines):
    """A bullet point; extra lines are indented to line up with the first."""
    text = VGroup(*lines).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    dot = Tex(r"$\bullet$", color=ACCENT).scale(TEXT_SCALE)
    dot.next_to(text[0], LEFT, buff=0.3)
    return VGroup(dot, text)


def build(self):
    self.new_slide("Causality Ignores Length Scales")

    bullets = VGroup(
        bullet(
            line(r"\emph{Causality}", " is agnostic of ",
                 r"\emph{length scales}", ".", highlight=[0, 2]),
        ),
        bullet(
            line("It does not matter if I am 1 cm away from you or 1 light year:"),
            line("all I care about is ", r"\emph{whether I can get to you}",
                 ".", highlight=[1]),
        ),
        bullet(
            line("It only cares about the ", r"\emph{sign}",
                 r" of $ds^2$, not the value.", highlight=[1]),
        ),
    ).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
    bullets.next_to(self.chrome[1], DOWN, buff=0.8).to_edge(LEFT, buff=0.9)

    for i, b in enumerate(bullets):
        if i:
            self.next_slide()
        self.play(FadeIn(b, shift=UP * 0.2))
