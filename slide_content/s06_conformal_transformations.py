"""Slide 6: "Conformal Transformations" title, then their definition.

Clicks:
  1) "Conformal Transformations" appears large in the centre
  2) it moves up into the usual title position (header bar + footer appear)
  3) the definition appears
"""

from manim import *
from theme import *


def build(self):
    self.new_slide()  # empty slide: we build the header ourselves below

    # ---- 1) big centred title ---------------------------------------------
    big_title = Tex(r"\textbf{Conformal Transformations}").scale(1.4)
    self.play(Write(big_title), run_time=1.5)

    # ---- 2) title moves into the header position ----------------------------
    self.next_slide()
    self.chrome = self.make_chrome("Conformal Transformations")
    header, *rest = self.chrome
    self.play(ReplacementTransform(big_title, header), run_time=1.2)
    self.play(FadeIn(VGroup(*rest)), run_time=0.5)

    # ---- 3) definition -------------------------------------------------------
    self.next_slide()
    intro = Tex("Transformations of the form:").scale(0.85)
    eq = MathTex(
        r"x^\mu \;\rightarrow\; \tilde{x}^\mu = \Lambda(\vec{r}, t)\, x^\mu"
    ).scale(1.2)
    cond = MathTex(r"\text{for } \Lambda(\vec{r}, t) \neq 0").scale(0.85)

    intro.next_to(self.chrome[1], DOWN, buff=0.8).to_edge(LEFT, buff=0.9)
    eq.move_to(UP * 0.1)
    cond.next_to(eq, DOWN, buff=0.7)

    self.play(FadeIn(intro, shift=UP * 0.2))
    self.play(Write(eq), run_time=1.5)
    self.play(FadeIn(cond, shift=UP * 0.2))
