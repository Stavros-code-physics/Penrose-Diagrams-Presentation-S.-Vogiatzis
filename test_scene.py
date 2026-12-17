"""Test scene: Penrose diagram of Minkowski spacetime (radial part, r >= 0).

Render (low quality preview):
    manim -pql test_scene.py MinkowskiPenrose
High quality:
    manim -pqh test_scene.py MinkowskiPenrose

Compactification:  T = arctan(t+r) + arctan(t-r),  R = arctan(t+r) - arctan(t-r)
so the diagram is the triangle with i^- = (0,-pi), i^0 = (pi,0), i^+ = (0,pi).
"""

import numpy as np
from manim import *

K = 1.05                 # scale from (R, T) to scene units
ORIGIN_SHIFT = LEFT * 2.5
EPS = 1e-3


def to_scene(t, r):
    """Map Minkowski (t, r) to a scene point on the Penrose diagram."""
    a, b = np.arctan(t + r), np.arctan(t - r)
    T, R = a + b, a - b
    return np.array([K * R, K * T, 0.0]) + ORIGIN_SHIFT


def const_t_curve(t0, **kw):
    # r = tan(s), s in [0, pi/2)
    return ParametricFunction(
        lambda s: to_scene(t0, np.tan(s)), t_range=[0, PI / 2 - EPS], **kw
    )


def const_r_curve(r0, **kw):
    # t = tan(s), s in (-pi/2, pi/2)
    return ParametricFunction(
        lambda s: to_scene(np.tan(s), r0),
        t_range=[-PI / 2 + EPS, PI / 2 - EPS],
        **kw,
    )


class MinkowskiPenrose(Scene):
    def construct(self):
        i_minus = to_scene(-1e9, 0)
        i_plus = to_scene(1e9, 0)
        i_zero = ORIGIN_SHIFT + K * PI * RIGHT

        title = Tex("Penrose diagram of Minkowski spacetime").scale(0.8).to_edge(UP)
        title.shift(RIGHT * 2.5)

        boundary = Polygon(i_minus, i_zero, i_plus, color=WHITE, stroke_width=3)

        labels = VGroup(
            MathTex("i^+").next_to(i_plus, UP, buff=0.1),
            MathTex("i^-").next_to(i_minus, DOWN, buff=0.1),
            MathTex("i^0").next_to(i_zero, RIGHT, buff=0.1),
            MathTex(r"\mathcal{I}^+").move_to((i_plus + i_zero) / 2 + 0.35 * (UP + RIGHT)),
            MathTex(r"\mathcal{I}^-").move_to((i_minus + i_zero) / 2 + 0.35 * (DOWN + RIGHT)),
            MathTex("r=0").scale(0.7).rotate(PI / 2).next_to(ORIGIN_SHIFT, LEFT, buff=0.15),
        )

        t_lines = VGroup(*[
            const_t_curve(t0, color=BLUE, stroke_width=2) for t0 in (-3, -1.5, -0.5, 0, 0.5, 1.5, 3)
        ])
        r_lines = VGroup(*[
            const_r_curve(r0, color=RED, stroke_width=2) for r0 in (0.5, 1, 2, 4)
        ])

        legend = VGroup(
            VGroup(Line(ORIGIN, 0.5 * RIGHT, color=BLUE), Tex("$t=$ const").scale(0.6)).arrange(RIGHT),
            VGroup(Line(ORIGIN, 0.5 * RIGHT, color=RED), Tex("$r=$ const").scale(0.6)).arrange(RIGHT),
            VGroup(Line(ORIGIN, 0.5 * RIGHT, color=YELLOW), Tex("light ray").scale(0.6)).arrange(RIGHT),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(DR)

        metric = MathTex(
            r"ds^2 = -dt^2 + dr^2 + r^2 d\Omega^2"
        ).scale(0.75).next_to(title, DOWN, buff=0.5)

        # --- animation ---
        self.play(Write(title))
        self.play(Write(metric))
        self.play(Create(boundary), run_time=2)
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.2))
        self.play(Create(t_lines), run_time=2)
        self.play(Create(r_lines), run_time=2)
        self.play(FadeIn(legend))

        # Ingoing light ray from I^- through r = 0, reflected out to I^+ (45 degree lines)
        start = to_scene(-1e9, 1e9 - 2)          # on I^-  (v = t + r = -2)
        bounce = to_scene(-2, 0)
        end = to_scene(1e9, 1e9 + 2)             # on I^+  (u = t - r = -2)
        ray = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([start, bounce, end])
        photon = Dot(start, color=YELLOW)
        self.add(photon)
        self.play(Create(ray), MoveAlongPath(photon, ray), run_time=3, rate_func=linear)
        self.wait(2)
