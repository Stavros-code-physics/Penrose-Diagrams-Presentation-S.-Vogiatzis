"""Slide 11: Example 1, Minkowski spacetime in null coordinates.

Clicks:
  1) the (r, t) spacetime diagram (r >= 0) with its grid of constant t and r
  2) the metric ds^2 = -dt^2 + dr^2 + r^2 dOmega^2 (right, near the top)
  3) the null coordinates u = t - r, v = t + r
  4) arrow down to ds^2 = -du dv + (u - v)^2 / 4 dOmega^2
  5) the transformation is applied to the grid: the constant-t and constant-r
     lines turn into constant-u (outgoing) and constant-v (ingoing) light rays
"""

import numpy as np
from manim import *
from theme import *

GRID_COLOR = GREY_C
AXIS_COLOR = GREY_A
U_COLOR = TEAL_C      # u = const: outgoing light rays
V_COLOR = ACCENT      # v = const: ingoing light rays

# ---- the (r, t) region drawn: 0 <= r <= R, -T <= t <= T (c = 1) ----------------
R, T = 4.0, 2.5
STEP = 0.5
ORIGIN_PT = np.array([-5.7, -0.5, 0.0])  # scene position of r = 0, t = 0
SCALE = 1.0                              # scene units per unit of r, t

COL_X = 3.75          # centre of the equation column (right half)


def pt(r, t):
    """(r, t) -> scene point."""
    return ORIGIN_PT + SCALE * np.array([r, t, 0.0])


def seg(a, b, color, width=2.0):
    return Line(pt(*a), pt(*b), color=color, stroke_width=width)


def null_segment(start, direction, color):
    """Light ray from `start` along (1, +1) (u = const) or (1, -1) (v = const),
    up to the edge of the region. None if it has zero length."""
    r0, t0 = start
    room_t = T - t0 if direction > 0 else t0 + T
    length = min(R - r0, room_t)
    if length < 1e-9:
        return None
    return seg(start, (r0 + length, t0 + direction * length), color, 2.5)


def build(self):
    self.new_slide("Example 1, Minkowski ST")

    # ---- 1) the standard (r, t) diagram ---------------------------------------
    ts = np.arange(-T, T + 1e-9, STEP)
    rs = np.arange(STEP, R + 1e-9, STEP)
    horiz = [seg((0, t), (R, t), GRID_COLOR) for t in ts]   # t = const
    vert = [seg((r, -T), (r, T), GRID_COLOR) for r in rs]   # r = const
    grid = VGroup(*horiz, *vert)

    t_axis = Arrow(pt(0, -T), pt(0, T + 0.4), buff=0, color=AXIS_COLOR,
                   stroke_width=3, max_tip_length_to_length_ratio=0.04)
    r_axis = Arrow(pt(0, 0), pt(R + 0.4, 0), buff=0, color=AXIS_COLOR,
                   stroke_width=3, max_tip_length_to_length_ratio=0.06)
    t_lbl = MathTex("t").scale(0.8).next_to(t_axis.get_end(), UP, buff=0.1)
    r_lbl = MathTex("r").scale(0.8).next_to(r_axis.get_end(), RIGHT, buff=0.12)
    r0_lbl = MathTex("r = 0", color=MUTED).scale(0.55)
    r0_lbl.next_to(pt(0, -T), DOWN, buff=0.15)
    axes = VGroup(t_axis, r_axis, t_lbl, r_lbl, r0_lbl).set_z_index(3)

    self.play(
        LaggedStart(*[Create(l) for l in grid], lag_ratio=0.04),
        GrowArrow(t_axis), GrowArrow(r_axis),
        run_time=2,
    )
    self.play(FadeIn(t_lbl), FadeIn(r_lbl), FadeIn(r0_lbl))

    # ---- 2) the metric ------------------------------------------------------------
    self.next_slide()
    metric = MathTex(r"ds^2 = -dt^2 + dr^2 + r^2\, d\Omega^2").scale(0.9)
    metric.next_to(self.chrome[1], DOWN, buff=0.45).set_x(COL_X)
    self.play(Write(metric), run_time=1.5)

    # ---- 3) the null coordinates -------------------------------------------------
    self.next_slide()
    u_def = MathTex("u", "= t - r").scale(0.85)
    v_def = MathTex("v", "= t + r").scale(0.85)
    u_def[0].set_color(U_COLOR)
    v_def[0].set_color(V_COLOR)
    uv = VGroup(u_def, v_def).arrange(DOWN, buff=0.25)
    v_def.align_to(u_def, LEFT)
    uv.next_to(metric, DOWN, buff=0.45).set_x(COL_X)
    self.play(FadeIn(u_def, shift=UP * 0.2))
    self.play(FadeIn(v_def, shift=UP * 0.2))

    # ---- 4) arrow down to the metric in (u, v) -------------------------------------
    self.next_slide()
    arrow = Arrow(UP * 0.4, DOWN * 0.4, buff=0, color=ACCENT, stroke_width=5)
    arrow.next_to(uv, DOWN, buff=0.25).set_x(COL_X)
    new_metric = MathTex(
        r"ds^2 = -\,du\,dv + \frac{(u - v)^2}{4}\, d\Omega^2"
    ).scale(0.9)
    new_metric.next_to(arrow, DOWN, buff=0.25).set_x(COL_X)
    self.play(GrowArrow(arrow))
    self.play(Write(new_metric), run_time=1.5)

    # ---- 5) apply the transformation to the grid -----------------------------------
    # Every grid line pivots about its end on the t axis (or on the top / bottom
    # edge) into the light rays through that point: up-right gives u = const,
    # down-right gives v = const.
    self.next_slide()
    sources, targets, leftovers = VGroup(), VGroup(), VGroup()
    arcs = []  # turning angle of each line about its pivot
    for t, line in zip(ts, horiz):
        made = False
        for direction, color in ((1, U_COLOR), (-1, V_COLOR)):
            ray = null_segment((0, t), direction, color)
            if ray is not None:
                sources.add(line.copy())
                targets.add(ray)
                arcs.append(direction * PI / 4)
                made = True
        if not made:
            leftovers.add(line.copy())
    for r, line in zip(rs, vert):
        # u-ray starts at the bottom end, v-ray at the top end
        made = False
        for start, direction, color in (((r, -T), 1, U_COLOR), ((r, T), -1, V_COLOR)):
            ray = null_segment(start, direction, color)
            if ray is not None:
                sources.add(seg(start, (r, -start[1]), GRID_COLOR))  # pivot end first
                targets.add(ray)
                arcs.append(direction * PI / 4)
                made = True
        if not made:
            leftovers.add(line.copy())
    self.remove(*grid)  # the lines were added one by one by Create
    self.add(sources, leftovers)
    self.play(
        *[Transform(s, t, path_arc=a) for s, t, a in zip(sources, targets, arcs)],
        FadeOut(leftovers),
        run_time=3,
    )

    def legend_row(color, angle, label, note):
        swatch = Line(ORIGIN, RIGHT * 0.5, color=color, stroke_width=5).rotate(angle)
        eq = MathTex(label, color=color).scale(0.7)
        txt = Tex(note, color=MUTED).scale(0.55)
        return VGroup(swatch, eq, txt).arrange(RIGHT, buff=0.25)

    legend = VGroup(
        legend_row(U_COLOR, PI / 4, r"u = \text{const}", "outgoing light rays"),
        legend_row(V_COLOR, -PI / 4, r"v = \text{const}", "ingoing light rays"),
    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    legend.next_to(new_metric, DOWN, buff=0.5).set_x(COL_X)
    self.play(FadeIn(legend, shift=UP * 0.2))

    # The next slide (s12) continues on this picture: hand it what is on screen.
    self.minkowski = dict(
        grid=sources, t_axis=t_axis, r_axis=r_axis,
        t_lbl=t_lbl, r_lbl=r_lbl, r0_lbl=r0_lbl,
        metric=metric, uv=uv, arrow=arrow, new_metric=new_metric, legend=legend,
    )
