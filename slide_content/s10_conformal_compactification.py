"""Slide 10: conformal compactification, infinity as the set where Lambda = 0.

Clicks:
  1) Lambda -> 0 as |r| and/or t -> infinity
  2) "In this case 'infinity' can be identified as those points for which Lambda = 0."
  3) centred conclusion: "Conformal compactification of the spacetime"
"""

from manim import *
from theme import *

TEXT_SCALE = 0.8


def build(self):
    self.new_slide("Conformal Compactification")

    # ---- 1) the choice of Lambda ----------------------------------------------
    eq = MathTex(
        r"\Lambda \rightarrow 0 \quad \text{as} \quad "
        r"|\vec{r}| \;\text{ and / or }\; t \rightarrow \infty"
    ).scale(1.1).move_to(UP * 1.3)
    self.play(Write(eq), run_time=1.5)

    # ---- 2) infinity = points where Lambda = 0 --------------------------------
    self.next_slide()
    statement = Tex(
        r"In this case `infinity' can be identified as the set of points for which ",
        r"$\Lambda = 0$",
        ".",
    ).scale(TEXT_SCALE)
    statement[1].set_color(ACCENT)
    statement.next_to(eq, DOWN, buff=0.9)
    self.play(FadeIn(statement, shift=UP * 0.2))

    # ---- 3) centred conclusion -------------------------------------------------
    self.next_slide()
    conclusion = Tex(r"\textbf{Conformal compactification of the spacetime}",
                     color=ACCENT).scale(0.95)
    conclusion.next_to(statement, DOWN, buff=1.0)
    conclusion.set_x(0)
    box = SurroundingRectangle(conclusion, color=ACCENT, buff=0.3, corner_radius=0.1)
    self.play(Write(conclusion), run_time=1.5)
    self.play(Create(box))
