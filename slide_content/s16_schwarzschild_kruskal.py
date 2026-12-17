"""Slide 16: Example 3, Schwarzschild: the Kruskal diagram becomes the Penrose diagram.

Figures and checks: mathematica/schwarzschild_penrose.nb (GREAT package).
Units M = 1. Relations used (the same as in the notebook):

    Kruskal:  T^2 - X^2 = (1 - r/2) e^{r/2},   region I: T = X tanh(t/4)
    Penrose:  U~ = arctan(T - X), V~ = arctan(T + X)
              r~ = (V~ - U~)/2 (right), t~ = (V~ + U~)/2 (up)   (as on slides 12-13)

Clicks:
  1) Schwarzschild metric -> Kruskal metric, and the Kruskal diagram
  2) arrow down to the compactified metric; the Kruskal picture is mapped point
     by point to (r~, t~)
  3) the mapped curves are completed to the whole spacetime: horizons, r = 0,
     scri+-, i0, i+-, regions I-IV, and a key to the lines

Slide 17 reuses `penrose_diagram()` from this file.
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s13_minkowski_infinities import (
    NULL_COLOR, SCR_TEMPLATE, SPATIAL_COLOR, TEMPORAL_COLOR, open_point,
)

CENTER = np.array([-3.5, -0.2, 0.0])   # scene point of X = T = 0 and of r~ = t~ = 0
K_SCALE = 1.05                            # scene units per Kruskal unit
P_SCALE = 2.0                             # scene units per Penrose unit
XM, TM = 3.0, 1.6                         # Kruskal box drawn: |X| <= XM, |T| <= TM

R_OUT = (2.5, 3.0, 3.5, 4.0)              # r = const outside the horizon (regions I, III)
R_IN = (0.5, 1.0, 1.5)                    # r = const inside (regions II, IV)
T_VALS = (-8, -4, -2, 2, 4, 8)            # t = const lines (t = 0 is drawn by the axes)

R_COLOR = ACCENT
GRID_COLOR = GREY_C
HORIZON_COLOR = GREEN_C
SING_COLOR = RED_C

COL_X = 3.55          # centre of the text column
EQ_SCALE = 0.58


def c_of_r(r):
    """UV = T^2 - X^2 on the surface r = const."""
    return (1 - r / 2) * np.exp(r / 2)


# ---- Kruskal picture ---------------------------------------------------------------------------
def kpt(X, T):
    return CENTER + K_SCALE * np.array([X, T, 0.0])


def kcurve(X, T, color, width=2.0):
    """Polyline through Kruskal points, keeping only the part inside the box."""
    keep = (np.abs(X) <= XM + 1e-9) & (np.abs(T) <= TM + 1e-9)
    pts = [kpt(x, t) for x, t in zip(X[keep], T[keep])]
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners(pts)
    return c


def to_penrose(p):
    """Scene point of the Kruskal picture -> scene point of the Penrose picture."""
    X, T = ((p - CENTER) / K_SCALE)[:2]
    u, v = np.arctan(T - X), np.arctan(T + X)
    return CENTER + P_SCALE * np.array([(v - u) / 2, (v + u) / 2, 0.0])


def P(rt, tt):
    return CENTER + P_SCALE * np.array([rt, tt, 0.0])


def pcurve(u, v, color, width=2.0, flip_r=False, flip_t=False):
    rt, tt = (v - u) / 2, (v + u) / 2
    if flip_r:
        rt = -rt
    if flip_t:
        tt = -tt
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners([P(a, b) for a, b in zip(rt, tt)])
    return c


V_GRID = np.linspace(1e-4, PI / 2 - 1e-4, 400)


def kruskal_and_targets():
    """Pairs (Kruskal curve, full Penrose curve), in matching order, grouped by kind."""
    s_t = np.linspace(-TM, TM, 400)
    s_x = np.linspace(-XM, XM, 600)
    pairs = {"r_out": [], "r_in": [], "t": [], "horizon": [], "sing": []}

    for r in R_OUT:
        X = np.sqrt(s_t ** 2 - c_of_r(r))
        u = np.arctan(c_of_r(r) / np.tan(V_GRID))
        for side in (1, -1):
            pairs["r_out"].append((kcurve(side * X, s_t, R_COLOR, 2.5),
                                   pcurve(u, V_GRID, R_COLOR, 2.5, flip_r=side < 0)))
    for r in R_IN:
        T = np.sqrt(s_x ** 2 + c_of_r(r))
        u = np.arctan(c_of_r(r) / np.tan(V_GRID))
        for side in (1, -1):
            pairs["r_in"].append((kcurve(s_x, side * T, GRID_COLOR),
                                  pcurve(u, V_GRID, GRID_COLOR, flip_t=side < 0)))
    s_pos = np.linspace(0, XM, 400)
    for t in T_VALS:
        th = np.tanh(t / 4)
        # regions I and III: T = X tanh(t/4); region III is the point reflection of I
        u = np.arctan(-np.exp(-t / 2) * np.tan(V_GRID))
        for side in (1, -1):
            pairs["t"].append((kcurve(side * s_pos, side * s_pos * th, GRID_COLOR),
                               pcurve(u, V_GRID, GRID_COLOR, flip_r=side < 0, flip_t=side < 0)))
        # regions II and IV: X = T tanh(t/4), up to the singularity |T| = cosh(t/4)
        tt = np.linspace(0, min(TM, np.cosh(t / 4)), 400)
        u = np.arctan(np.exp(-t / 2) * np.tan(V_GRID))
        ok = u + V_GRID <= PI / 2
        for side in (1, -1):
            pairs["t"].append((kcurve(side * tt * th, side * tt, GRID_COLOR),
                               pcurve(u[ok], V_GRID[ok], GRID_COLOR,
                                      flip_r=side < 0, flip_t=side < 0)))
    # horizons T = +-X: the diagonals through r~ = t~ = 0
    h = np.linspace(-TM, TM, 200)
    hp = np.linspace(-PI / 4, PI / 4, 200)
    for sign in (1, -1):
        target = VMobject(color=HORIZON_COLOR, stroke_width=3.5)
        target.set_points_as_corners([P(a, sign * a) for a in hp])
        pairs["horizon"].append((kcurve(h, sign * h, HORIZON_COLOR, 3.5).set_z_index(2),
                                 target.set_z_index(2)))
    # singularities T = +-sqrt(1 + X^2): horizontal lines t~ = +-pi/4
    xs = np.linspace(-np.sqrt(TM ** 2 - 1), np.sqrt(TM ** 2 - 1), 300)
    for sign in (1, -1):
        target = VMobject(color=SING_COLOR, stroke_width=5)
        target.set_points_as_corners([P(a, sign * PI / 4) for a in np.linspace(-PI / 4, PI / 4, 100)])
        pairs["sing"].append((kcurve(xs, sign * np.sqrt(1 + xs ** 2), SING_COLOR, 5), target))
    return pairs


# ---- the finished Penrose diagram (also used on slide 17) ------------------------------------
def boundary_and_labels(center=None, scale=None):
    """scri lines, i0 / i+- points and their labels, region labels."""
    def Q(rt, tt):
        return (CENTER if center is None else center) + \
            (P_SCALE if scale is None else scale) * np.array([rt, tt, 0.0])

    scri = VGroup()
    for sr in (1, -1):
        for st in (1, -1):
            scri.add(Line(Q(sr * PI / 2, 0), Q(sr * PI / 4, st * PI / 4),
                          color=NULL_COLOR, stroke_width=3))

    def lbl(tex, color, at, direction, buff=0.12):
        return MathTex(tex, color=color, tex_template=SCR_TEMPLATE).scale(0.6)\
            .next_to(at, direction, buff=buff)

    pts, labels = VGroup(), VGroup()
    for sr in (1, -1):
        i0 = Q(sr * PI / 2, 0)
        pts.add(open_point(i0, SPATIAL_COLOR))
        labels.add(lbl("i_0", SPATIAL_COLOR, i0, RIGHT if sr > 0 else LEFT))
        for st, name in ((1, "i_+"), (-1, "i_-")):
            p = Q(sr * PI / 4, st * PI / 4)
            pts.add(open_point(p, TEMPORAL_COLOR))
            labels.add(lbl(name, TEMPORAL_COLOR, p, np.array([sr, st, 0.0])))
        labels.add(lbl(r"\mathscr{I}^+", NULL_COLOR, Q(sr * 3 * PI / 8, PI / 8), UR * sr if sr > 0 else UL))
        labels.add(lbl(r"\mathscr{I}^-", NULL_COLOR, Q(sr * 3 * PI / 8, -PI / 8), DR if sr > 0 else DL))
    labels.add(MathTex("r = 0", color=SING_COLOR).scale(0.55).next_to(Q(0, PI / 4), UP, buff=0.1))
    pts.set_z_index(4)
    return scri, pts, labels


def region_labels(where):
    """Roman numerals at the given scene points (dict name -> point)."""
    group = VGroup()
    for name, p in where.items():
        t = Tex(rf"\textbf{{{name}}}").scale(0.6).move_to(p)
        t.set_stroke(BG_COLOR, width=6, background=True)
        group.add(t)
    return group


PENROSE_REGION_POS = {"I": (1.02, 0.0), "II": (0.0, 0.47), "III": (-1.02, 0.0), "IV": (0.0, -0.47)}


def penrose_diagram(center=CENTER, scale=P_SCALE, r_out=R_OUT, with_grid=True):
    """The complete Penrose diagram as one VGroup (for slide 17)."""
    def Q(rt, tt):
        return center + scale * np.array([rt, tt, 0.0])

    def qc(u, v, color, width=2.0, flip_r=False, flip_t=False):
        rt, tt = (v - u) / 2, (v + u) / 2
        rt = -rt if flip_r else rt
        tt = -tt if flip_t else tt
        c = VMobject(color=color, stroke_width=width)
        c.set_points_as_corners([Q(a, b) for a, b in zip(rt, tt)])
        return c

    grid = VGroup()
    if with_grid:
        for r in r_out:
            u = np.arctan(c_of_r(r) / np.tan(V_GRID))
            for side in (1, -1):
                grid.add(qc(u, V_GRID, GRID_COLOR, 1.5, flip_r=side < 0))
        for r in R_IN:
            u = np.arctan(c_of_r(r) / np.tan(V_GRID))
            for side in (1, -1):
                grid.add(qc(u, V_GRID, GRID_COLOR, 1.5, flip_t=side < 0))
    horizons = VGroup(Line(Q(-PI / 4, -PI / 4), Q(PI / 4, PI / 4)),
                      Line(Q(-PI / 4, PI / 4), Q(PI / 4, -PI / 4))).set_stroke(HORIZON_COLOR, 3).set_z_index(2)
    sing = VGroup(Line(Q(-PI / 4, PI / 4), Q(PI / 4, PI / 4)),
                  Line(Q(-PI / 4, -PI / 4), Q(PI / 4, -PI / 4))).set_stroke(SING_COLOR, 5)
    scri, pts, labels = boundary_and_labels(center, scale)
    regions = region_labels({k: Q(*v) for k, v in PENROSE_REGION_POS.items()})
    return VGroup(grid, horizons, sing, scri, pts, labels, regions)


# ---- the slide ------------------------------------------------------------------------------
def build(self):
    self.new_slide("Example 3, Schwarzschild black hole")
    rule = self.chrome[1]

    # ---- 1) metric -> Kruskal metric, and the Kruskal diagram -------------------------------------
    schw = MathTex(
        r"ds^2 = -\left(1 - \frac{2M}{r}\right) dt^2 + \frac{dr^2}{1 - 2M/r} + r^2 d\Omega^2"
    ).scale(EQ_SCALE)
    schw.next_to(rule, DOWN, buff=0.35).set_x(COL_X)
    arrow1 = Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=ACCENT, stroke_width=5)
    arrow1.next_to(schw, DOWN, buff=0.15).set_x(COL_X)
    kr_metric = MathTex(
        r"ds^2 = \frac{32M^3}{r}\, e^{-r/2M} \left(-dT^2 + dX^2\right) + r^2 d\Omega^2"
    ).scale(EQ_SCALE)
    kr_metric.next_to(arrow1, DOWN, buff=0.15).set_x(COL_X)
    kr_rel = MathTex(r"T^2 - X^2 = \left(1 - \frac{r}{2M}\right) e^{r/2M}", color=MUTED)\
        .scale(EQ_SCALE * 0.9)
    kr_rel.next_to(kr_metric, DOWN, buff=0.15).set_x(COL_X)

    pairs = kruskal_and_targets()
    kr = {k: VGroup(*[a for a, _ in v]) for k, v in pairs.items()}
    x_axis = Arrow(kpt(-XM - 0.2, 0), kpt(XM + 0.35, 0), buff=0, color=GREY_B, stroke_width=2.5,
                   max_tip_length_to_length_ratio=0.03)
    t_axis = Arrow(kpt(0, -TM - 0.1), kpt(0, TM + 0.35), buff=0, color=GREY_B, stroke_width=2.5,
                   max_tip_length_to_length_ratio=0.06)
    x_lbl = MathTex("X").scale(0.6).next_to(x_axis.get_end(), DOWN, buff=0.1)
    t_lbl = MathTex("T").scale(0.6).next_to(t_axis.get_end(), RIGHT, buff=0.1)
    kr_regions_pos = {"I": kpt(2.2, 0.35), "II": kpt(0, 0.55), "III": kpt(-2.2, 0.35),
                      "IV": kpt(0, -0.55)}
    regions = region_labels(kr_regions_pos)
    names = list(kr_regions_pos)

    self.play(Write(schw), run_time=1.5)
    self.play(GrowArrow(arrow1))
    self.play(Write(kr_metric), FadeIn(kr_rel), run_time=1.8)
    self.play(GrowArrow(x_axis), GrowArrow(t_axis), FadeIn(x_lbl), FadeIn(t_lbl),
              Create(kr["horizon"]), run_time=1.2)
    self.play(LaggedStart(Create(kr["r_out"]), Create(kr["r_in"]), Create(kr["t"]),
                          lag_ratio=0.3), Create(kr["sing"]), run_time=2.5)
    self.play(FadeIn(regions))

    # ---- 2) compactified metric, then map the picture point by point -----------------------------
    self.next_slide()
    arrow2 = Arrow(UP * 0.3, DOWN * 0.3, buff=0, color=ACCENT, stroke_width=5)
    arrow2.next_to(kr_rel, DOWN, buff=0.15).set_x(COL_X)
    how = MathTex(r"\tan\tilde{U} = T - X,\ \ \tan\tilde{V} = T + X", color=MUTED).scale(0.45)
    how.next_to(arrow2, LEFT, buff=0.25)
    pen_metric = MathTex(
        r"ds^2 = \frac{32M^3}{r}\, e^{-r/2M}\, "
        r"\frac{-\,d\tilde{U}\, d\tilde{V}}{\cos^2\tilde{U}\,\cos^2\tilde{V}} + r^2 d\Omega^2"
    ).scale(EQ_SCALE)
    pen_metric.next_to(arrow2, DOWN, buff=0.15).set_x(COL_X)
    self.play(GrowArrow(arrow2), FadeIn(how))
    self.play(Write(pen_metric), run_time=1.8)

    tips = VGroup(*x_axis.pop_tips(), *t_axis.pop_tips())
    self.add(tips)
    curves = VGroup(*kr.values())
    self.play(
        ApplyPointwiseFunction(to_penrose, VGroup(curves, x_axis, t_axis)),
        FadeOut(tips), FadeOut(x_lbl), FadeOut(t_lbl), FadeOut(regions),
        run_time=3.5,
    )

    # ---- 3) complete the diagram --------------------------------------------------------------------
    self.next_slide()
    scri, pts, labels = boundary_and_labels()
    new_regions = region_labels({k: P(*v) for k, v in PENROSE_REGION_POS.items()})
    self.play(
        *[Transform(a, b) for kind in pairs.values() for a, b in kind],
        FadeOut(x_axis), FadeOut(t_axis),
        Create(scri),
        run_time=2,
    )
    self.play(FadeIn(pts), FadeIn(labels), FadeIn(new_regions))

    def key_row(swatch, text):
        return VGroup(swatch, Tex(text, color=MUTED).scale(0.48)).arrange(RIGHT, buff=0.25)

    def swatch(color, width):
        return Line(ORIGIN, RIGHT * 0.45, color=color, stroke_width=width)

    key = VGroup(
        key_row(swatch(R_COLOR, 3), r"$r = $ const $> 2M$"),
        key_row(swatch(GRID_COLOR, 2), r"$t = $ const, and $r = $ const $< 2M$"),
        key_row(swatch(HORIZON_COLOR, 3.5), r"horizons $r = 2M$"),
        key_row(swatch(SING_COLOR, 5), r"singularity $r = 0$"),
    ).arrange_in_grid(rows=2, cols=2, buff=(0.6, 0.15), col_alignments="ll")
    key.next_to(P(0, -PI / 4), DOWN, buff=0.55).set_x(CENTER[0])
    self.play(FadeIn(key, shift=UP * 0.15))
