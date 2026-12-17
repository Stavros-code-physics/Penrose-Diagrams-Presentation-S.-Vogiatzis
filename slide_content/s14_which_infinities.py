"""Slide 14: "What infinities are these?", one sentence for each.

Clicks:
  1) "What infinities are these?" appears large in the centre
  2) it moves up into the usual title position (header bar + footer appear)
  3) i_0
  4) i_+-
  5) scri^-
  6) scri^+
"""

from manim import *
from theme import *

from slide_content.s13_minkowski_infinities import (
    NULL_COLOR, SCR_TEMPLATE, SPATIAL_COLOR, TEMPORAL_COLOR,
)

TITLE = "What infinities are these?"
TEXT_SCALE = 0.72

ITEMS = [  # symbol, colour, sentence
    (r"i_0", SPATIAL_COLOR,
     r"\emph{Spatial infinity}: where every spacelike geodesic ends "
     r"($r \to \infty$ at fixed $t$)."),
    (r"i_\pm", TEMPORAL_COLOR,
     r"\emph{Future / past timelike infinity}: where every timelike geodesic "
     r"(a massive observer) ends / begins."),
    (r"\mathscr{I}^-", NULL_COLOR,
     r"\emph{Past null infinity}: where every incoming light ray comes from."),
    (r"\mathscr{I}^+", NULL_COLOR,
     r"\emph{Future null infinity}: where every outgoing light ray ends up."),
]


def build(self):
    self.new_slide()  # empty slide: we build the header ourselves below

    # ---- 1) big centred title ---------------------------------------------
    big_title = Tex(rf"\textbf{{{TITLE}}}").scale(1.4)
    self.play(Write(big_title), run_time=1.5)

    # ---- 2) title moves into the header position ----------------------------
    self.next_slide()
    self.chrome = self.make_chrome(TITLE)
    header, *rest = self.chrome
    self.play(ReplacementTransform(big_title, header), run_time=1.2)
    self.play(FadeIn(VGroup(*rest)), run_time=0.5)

    # ---- 3-6) one infinity per click -------------------------------------------
    rows = VGroup()
    for symbol, color, sentence in ITEMS:
        sym = MathTex(symbol, r":", tex_template=SCR_TEMPLATE).scale(TEXT_SCALE * 1.2)
        sym[0].set_color(color)
        text = Tex(sentence, tex_environment="flushleft").scale(TEXT_SCALE)
        rows.add(VGroup(sym, text))
    rows_layout = VGroup(*[r[1] for r in rows]).arrange(DOWN, buff=0.75, aligned_edge=LEFT)
    # symbols in their own column, colons lined up, each level with its sentence
    sym_right = max(r[0].width for r in rows)
    rows_layout.next_to(self.chrome[1], DOWN, buff=0.9).to_edge(LEFT, buff=0.9 + sym_right + 0.3)
    for sym, text in rows:
        sym.next_to(text, LEFT, buff=0.3)
        sym.set_x(text.get_left()[0] - 0.3, direction=RIGHT)

    for row in rows:
        self.next_slide()
        self.play(FadeIn(row, shift=UP * 0.2))
