"""Slide 4: Penrose's causal definition of a black hole.

Clicks:
  1) a black disc with a white outline appears in the centre
  2) it moves to the left; first bullet appears on the right
  3) second bullet
  4) third bullet
"""

from manim import *
from theme import *

TEXT_SCALE = 0.7


def bullet(*lines, highlight=()):
    """A bullet point made of manually broken lines.

    Each entry of `lines` is either a string or a tuple of strings (parts of
    one line). `highlight` lists (line index, part index) pairs to colour.
    """
    rows = VGroup()
    for li, ln in enumerate(lines):
        parts = ln if isinstance(ln, tuple) else (ln,)
        row = Tex(*parts).scale(TEXT_SCALE)
        for (hl, hp) in highlight:
            if hl == li:
                row[hp].set_color(ACCENT)
        rows.add(row)
    rows.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    dot = MathTex(r"\bullet", color=ACCENT).scale(TEXT_SCALE)
    dot.next_to(rows[0], LEFT, buff=0.25)
    return VGroup(dot, rows)


def build(self):
    self.new_slide("Black Holes")

    # ---- 1) the "black hole" ---------------------------------------------
    hole = Circle(radius=1.6, color=WHITE, stroke_width=4,
                  fill_color=BLACK, fill_opacity=1).shift(DOWN * 0.3)
    self.play(Create(hole), run_time=1.5)

    # ---- 2-4) circle moves left, bullets one per click -----------------------
    self.next_slide()
    bullets = VGroup(
        bullet(
            "A black hole is a ``region of spacetime from which",
            r"no signal can escape to infinity'' (Penrose).",
        ),
        bullet(
            "Makes no sense quantitatively because infinity",
            "is not part of our spacetime.",
        ),
        bullet(
            ("Is profound when examining the ", r"\emph{causal structure}"),
            "of the spacetime.",
            highlight=[(0, 1)],
        ),
    ).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
    bullets.move_to(RIGHT * 1.9 + DOWN * 0.3)

    self.play(hole.animate.scale(0.75).move_to(LEFT * 4.7 + DOWN * 0.3))
    for i, b in enumerate(bullets):
        if i > 0:
            self.next_slide()
        self.play(FadeIn(b, shift=RIGHT * 0.3))
