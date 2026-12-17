"""Slide 9: the interval under a conformal transformation; causality unchanged.

Clicks:
  1) ds^2 -> d~s^2 = Lambda^2 ds^2
  2) "Since the sign of the interval doesn't change, causality is unaffected."
  3) the question about the point at infinity
"""

from manim import *
from theme import *

TEXT_SCALE = 0.8


def build(self):
    self.new_slide("Conformal Transformations")

    # ---- 1) the transformed interval ----------------------------------------
    eq = MathTex(
        r"ds^2 \;\rightarrow\; d\tilde{s}^2 = \Lambda^2\, ds^2"
    ).scale(1.3).move_to(UP * 1.1)
    self.play(Write(eq), run_time=1.5)

    # ---- 2) consequence -------------------------------------------------------
    self.next_slide()
    statement = Tex(
        r"Since the \emph{sign} of the interval doesn't change, ",
        r"causality is unaffected.",
    ).scale(TEXT_SCALE)
    statement[0].set_color(TEXT_COLOR)
    statement[1].set_color(ACCENT)
    statement.next_to(eq, DOWN, buff=0.9)
    self.play(FadeIn(statement, shift=UP * 0.2))

    # ---- 3) the question --------------------------------------------------------
    self.next_slide()
    question = Tex(
        r"How can we use this to make sense of the \emph{point at infinity}?"
    ).scale(TEXT_SCALE)
    question.next_to(statement, DOWN, buff=1.0)
    box = SurroundingRectangle(question, color=ACCENT, buff=0.25, corner_radius=0.1)
    self.play(FadeIn(question, shift=UP * 0.2))
    self.play(Create(box))
