"""Slide 2: outline, one bullet revealed per click."""

from manim import *
from theme import *


def build(self):
    self.new_slide("Outline")
    items = self.bullet_list(
        "Causality does not care about length scales",
        "Conformal Transformations and compactification",
        "Constructing a Penrose diagram",
        "Examples of Penrose diagrams",
    )
    for i, item in enumerate(items):
        if i > 0:
            self.next_slide()
        self.play(FadeIn(item, shift=RIGHT * 0.3))
