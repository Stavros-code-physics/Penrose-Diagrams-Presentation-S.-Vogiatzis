"""Slide 3: spacetime diagram, light cone, three events, and the sign of ds^2.

Clicks:
  1) (x, t) spacetime diagram forms (c = 1, t vertical)
  2) light cone from the origin
  3) three events: inside (timelike), on (null), outside (spacelike) the cone
  4) diagram slides left; the classification of ds^2 appears on the right
"""

from manim import *
from theme import *

TIMELIKE_COLOR = BLUE_C
NULL_COLOR = YELLOW
SPACELIKE_COLOR = RED_C
CONE_COLOR = YELLOW
L = 2.5  # half-width of the plotted region (same for x and t, so light rays are at 45 deg)


def build(self):
    self.new_slide("Causal Structure")

    # ---- 1) spacetime diagram ---------------------------------------------
    axes = Axes(
        x_range=[-L, L, 1],
        y_range=[-L, L, 1],
        x_length=5,
        y_length=5,  # equal scales => c = 1 lines at 45 degrees
        tips=True,
        axis_config={"color": GREY_A, "include_ticks": True},
    ).shift(DOWN * 0.45)
    x_label = MathTex("x").scale(0.8).next_to(axes.x_axis.get_end(), RIGHT, buff=0.15)
    t_label = MathTex("t").scale(0.8).next_to(axes.y_axis.get_end(), UP, buff=0.15)
    c_note = MathTex("c = 1", color=MUTED).scale(0.6)
    c_note.next_to(axes.c2p(L, L), RIGHT, buff=0.25)  # top-right, clear of the cone

    self.play(Create(axes), run_time=1.5)
    self.play(Write(x_label), Write(t_label), FadeIn(c_note))

    # ---- 2) light cone ------------------------------------------------------
    self.next_slide()
    ray1 = Line(axes.c2p(-L, -L), axes.c2p(L, L), color=CONE_COLOR, stroke_width=3)
    ray2 = Line(axes.c2p(-L, L), axes.c2p(L, -L), color=CONE_COLOR, stroke_width=3)
    future = Polygon(axes.c2p(0, 0), axes.c2p(-L, L), axes.c2p(L, L),
                     stroke_width=0, fill_color=CONE_COLOR, fill_opacity=0.12)
    past = Polygon(axes.c2p(0, 0), axes.c2p(-L, -L), axes.c2p(L, -L),
                   stroke_width=0, fill_color=CONE_COLOR, fill_opacity=0.12)
    future_lbl = Tex("future", color=CONE_COLOR).scale(0.5).move_to(axes.c2p(-0.55, 2.0))
    past_lbl = Tex("past", color=CONE_COLOR).scale(0.5).move_to(axes.c2p(-0.55, -2.0))

    # rays grow out of the origin in both directions
    self.play(
        GrowFromCenter(ray1), GrowFromCenter(ray2),
        run_time=1.5,
    )
    self.play(FadeIn(future), FadeIn(past), FadeIn(future_lbl), FadeIn(past_lbl))

    # ---- 3) three events ---------------------------------------------------
    self.next_slide()
    events = [
        ((0.5, 1.7), TIMELIKE_COLOR, "A", UR),   # inside the cone
        ((1.3, 1.3), NULL_COLOR, "B", RIGHT),    # on the cone
        ((1.9, 0.6), SPACELIKE_COLOR, "C", UP),  # outside the cone
    ]
    points = VGroup()
    for (x, t), color, name, direction in events:
        dot = Dot(axes.c2p(x, t), color=color, radius=0.09)
        lbl = MathTex(name, color=color).scale(0.7).next_to(dot, direction, buff=0.1)
        points.add(VGroup(dot, lbl))
    origin_dot = Dot(axes.c2p(0, 0), color=WHITE, radius=0.07)
    # sits left of the origin, between the x-axis and the light ray
    origin_lbl = MathTex("O").scale(0.6).move_to(origin_dot.get_center() + LEFT * 0.45 + UP * 0.18)

    self.play(FadeIn(origin_dot), FadeIn(origin_lbl))
    self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in points], lag_ratio=0.4))

    # ---- 4) move diagram left, equations on the right -----------------------
    self.next_slide()
    diagram = VGroup(axes, x_label, t_label, c_note, future, past, ray1, ray2,
                     future_lbl, past_lbl, origin_dot, origin_lbl, points)
    self.play(diagram.animate.scale(0.9).to_edge(LEFT, buff=0.8).shift(DOWN * 0.1))

    rows = VGroup()
    for (_, color, name, _), kind, rel in zip(
        events,
        ["Timelike", "Null", "Spacelike"],
        ["<", "=", ">"],
    ):
        row = MathTex(rf"\text{{{kind}}}", r":\quad", rf"ds^2 {rel} 0").scale(0.9)
        row[0].set_color(color)
        tag = MathTex(rf"({name})", color=color).scale(0.7)
        rows.add(VGroup(row, tag).arrange(RIGHT, buff=0.35))
    rows.arrange(DOWN, buff=0.6, aligned_edge=LEFT)
    # line up the colons
    colon_x = max(r[0][1].get_left()[0] for r in rows)
    for r in rows:
        r.shift(RIGHT * (colon_x - r[0][1].get_left()[0]))
    rows.move_to(RIGHT * 3.4 + DOWN * 0.4)

    self.play(LaggedStart(*[Write(r) for r in rows], lag_ratio=0.6), run_time=3)
