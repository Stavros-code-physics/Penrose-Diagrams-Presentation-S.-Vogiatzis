"""Slide 12: Example 1 continued, compactifying u and v with tan.

Continues directly from slide 11: the grid stays on screen (this slide uses
the objects slide 11 stored in `self.minkowski`), so it must come right after it.
Slide 13 continues from this one in the same way.

Clicks:
  1) the other equations fade; the metric in (u, v) moves to the top
  2) u = tan U~, v = tan V~
  3) U~, V~ in (-pi/2, pi/2)
  4) since r >= 0  ->  V~ >= U~
  5) arrow down to ds^2 = (2 cos U~ cos V~)^-2 [ -4 dU~ dV~ + sin^2(V~ - U~) dOmega^2 ]
  6) the grid is mapped to the (U~, V~) coordinates

In the last step each point is drawn at r~ = (V~ - U~)/2 (right) and
t~ = (V~ + U~)/2 (up), so lines of constant U~ or V~ are still 45 deg lines,
and the whole of Minkowski space would fill the triangle 0 <= r~ <= pi/2 - |t~|.
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s11_minkowski_example import (
    COL_X, ORIGIN_PT, SCALE, U_COLOR, V_COLOR,
)

PENROSE_SCALE = 1.5   # scene units per unit of r~, t~ (the triangle is pi * this tall)
PENROSE_ORIGIN = ORIGIN_PT + UP * 0.2  # scene position of r~ = t~ = 0


def to_penrose(p):
    """Scene point of the (r, t) picture -> scene point of the (U~, V~) picture."""
    r, t = ((p - ORIGIN_PT) / SCALE)[:2]
    Ut, Vt = np.arctan(t - r), np.arctan(t + r)
    rt, tt = (Vt - Ut) / 2, (Vt + Ut) / 2
    return PENROSE_ORIGIN + PENROSE_SCALE * np.array([rt, tt, 0.0])


def build(self):
    m = self.minkowski
    header, rule, footer_l, footer_r = self.chrome

    # ---- 1) same picture, next slide: keep the grid, move the (u, v) metric up -------
    self.next_slide()
    self.slide_number += 1
    new_number = Tex(str(self.slide_number), color=MUTED).scale(0.45)
    new_number.to_corner(DR, buff=0.3)
    metric = m["new_metric"]
    self.play(
        FadeOut(m["metric"]), FadeOut(m["uv"]), FadeOut(m["arrow"]), FadeOut(m["legend"]),
        metric.animate.scale(0.85).move_to(m["metric"]),  # smaller: more lines follow
        Transform(footer_r, new_number),
        run_time=1.2,
    )

    # ---- 2) u = tan U~, v = tan V~ --------------------------------------------------------
    self.next_slide()
    u_def = MathTex("u", r"= \tan", r"\tilde{U}").scale(0.8)
    v_def = MathTex("v", r"= \tan", r"\tilde{V}").scale(0.8)
    for eq, color in ((u_def, U_COLOR), (v_def, V_COLOR)):
        eq[0].set_color(color)
        eq[2].set_color(color)
    uv = VGroup(u_def, v_def).arrange(DOWN, buff=0.2)
    v_def.align_to(u_def, LEFT)
    uv.next_to(metric, DOWN, buff=0.25).set_x(COL_X)
    self.play(FadeIn(u_def, shift=UP * 0.2))
    self.play(FadeIn(v_def, shift=UP * 0.2))

    # ---- 3) their range --------------------------------------------------------------------
    self.next_slide()
    ranges = MathTex(
        r"\tilde{U},\ \tilde{V} \in \left( -\frac{\pi}{2},\, \frac{\pi}{2} \right)"
    ).scale(0.7)
    ranges.next_to(uv, DOWN, buff=0.22).set_x(COL_X)
    self.play(FadeIn(ranges, shift=UP * 0.2))

    # ---- 4) r >= 0 -------------------------------------------------------------------------
    self.next_slide()
    order = MathTex(
        r"\text{Since } r \geq 0 \;\rightarrow\; \tilde{V} \geq \tilde{U}"
    ).scale(0.7)
    order.next_to(ranges, DOWN, buff=0.22).set_x(COL_X)
    self.play(FadeIn(order, shift=UP * 0.2))

    # ---- 5) arrow down to the new metric ------------------------------------------------------
    self.next_slide()
    arrow = Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=ACCENT, stroke_width=5)
    arrow.next_to(order, DOWN, buff=0.18).set_x(COL_X)
    penrose_metric = MathTex(  # two lines, too wide for one
        r"\begin{aligned} ds^2 &= \left(2 \cos\tilde{U} \cos\tilde{V}\right)^{-2} \\"
        r" &\quad \times \left[ -4\, d\tilde{U}\, d\tilde{V}"
        r" + \sin^2\!\left(\tilde{V} - \tilde{U}\right) d\Omega^2 \right]"
        r"\end{aligned}"
    ).scale(0.68)
    penrose_metric.next_to(arrow, DOWN, buff=0.18).set_x(COL_X - 0.2)
    self.play(GrowArrow(arrow))
    self.play(Write(penrose_metric), run_time=2)

    # ---- 6) the grid moves to the (U~, V~) coordinates ---------------------------------------
    self.next_slide()
    t_axis, r_axis = m["t_axis"], m["r_axis"]
    tips = VGroup(*t_axis.pop_tips(), *r_axis.pop_tips())  # arrow tips don't map nicely
    self.add(tips)
    r0_lbl = m["r0_lbl"]
    r0_target = r0_lbl.copy().next_to(to_penrose(r0_lbl.get_top() + UP * 0.15), DOWN, buff=0.15)
    t0_lbl = MathTex("t = 0", color=MUTED).scale(0.55)
    t0_lbl.next_to(to_penrose(r_axis.get_end()), RIGHT, buff=0.15)
    self.play(
        ApplyPointwiseFunction(to_penrose, VGroup(m["grid"], t_axis, r_axis)),
        FadeOut(tips), FadeOut(m["t_lbl"]), FadeOut(m["r_lbl"]),
        Transform(r0_lbl, r0_target),
        run_time=3.5,
    )
    self.play(FadeIn(t0_lbl))

    # The next slide (s13) continues on this picture.
    m.update(t0_lbl=t0_lbl,
             equations=VGroup(metric, uv, ranges, order, arrow, penrose_metric))
