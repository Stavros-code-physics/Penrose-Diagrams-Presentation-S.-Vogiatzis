"""Slide 1: title slide (talk title, subtitle, author, venue, date)."""

from manim import *
from theme import *


def build(self):
    self.new_slide()  # no header on the title slide
    title = Tex(rf"\textbf{{{TALK_TITLE}}}").scale(1.6)
    subtitle = Tex("Causal structure of Space-Times", color=ACCENT).scale(0.9)
    rule = Line(LEFT * 4, RIGHT * 4, color=ACCENT)
    info = VGroup(
        Tex(AUTHOR).scale(0.8),
        Tex(VENUE, color=MUTED).scale(0.6),
        Tex(DATE, color=MUTED).scale(0.6),
    ).arrange(DOWN, buff=0.2)
    VGroup(title, subtitle, rule, info).arrange(DOWN, buff=0.4)

    self.play(Write(title))
    self.play(FadeIn(subtitle, shift=UP * 0.2), Create(rule))
    self.play(FadeIn(info))
