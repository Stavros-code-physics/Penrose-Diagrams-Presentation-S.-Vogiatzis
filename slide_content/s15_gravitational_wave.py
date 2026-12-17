"""Slide 15: Example 2, a gravitational wave in TT gauge and its Penrose diagram.

The physics and the figure come from mathematica/gw_tt_penrose.nb (GREAT
package); this slide redraws that figure with the same relations:

    a(t)   = sqrt(1 + h sin(w t))           metric of the (t, x) slice: -dt^2 + a^2 dx^2
    eta(t) = int_0^t ds / a(s)              conformal time: ds^2 = a^2 (-deta^2 + dx^2)
    U~ = arctan(eta - x), V~ = arctan(eta + x)
    r~ = (V~ - U~)/2 (right), t~ = (V~ + U~)/2 (up)      (same as slides 12-13)

Minkowski curve "r = L":                drawn at (T, X) = (t, L)
GW curve "proper distance L from x=0":  drawn at (T, X) = (eta(t), L / a(t))

Clicks:
  1) the TT-gauge metric, and the Minkowski Penrose diagram (r = L curves, light rays)
  2) arrow down to the compactified metric of the (t, x) slice
  3) what the grey lines and the light rays are
  4) the wave is switched on: h grows from 0 to 0.3, the orange curves (fixed
     proper distance L) peel off their Minkowski partners; their description appears
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s13_minkowski_infinities import (
    NULL_COLOR, SCR_TEMPLATE, SPATIAL_COLOR, TEMPORAL_COLOR, open_point,
)

# ---- parameters: the same as in the notebook ----------------------------------------
H_MAX = 0.3            # wave amplitude (hugely exaggerated; real waves: h ~ 1e-21)
OMEGA = 3.0            # angular frequency
LS = (0.4, 0.8, 1.2, 1.6)   # proper distances drawn (L h w / 2 < 1: curves stay timelike)

GW_COLOR = "#e0864f"
MINK_COLOR = GREY_B
GRID_COLOR = GREY_D
FILL_COLOR = ACCENT

COL_X = 2.0            # centre of the text column

# a bit larger than on slides 12-13 (r~ = t~ = 0 sits at PENROSE_ORIGIN)
PENROSE_SCALE = 1.6
PENROSE_ORIGIN = np.array([-5.9, -0.3, 0.0])
EQ_SCALE = 0.6
TXT_SCALE = 0.55

# time samples: fine near t = 0, coarser in the tails (the wiggles there are tiny)
TS = np.concatenate([np.arange(-60, -10, 0.05), np.arange(-10, 10, 0.005),
                     np.arange(10, 60.0001, 0.05)])


def P(rt, tt):
    """(r~, t~) -> scene point."""
    return PENROSE_ORIGIN + PENROSE_SCALE * np.array([rt, tt, 0.0])


I_PLUS, I_MINUS, I_ZERO = P(0, PI / 2), P(0, -PI / 2), P(PI / 2, 0)


def scale_factor(h):
    return np.sqrt(1 + h * np.sin(OMEGA * TS))


def conformal_time(a):
    """eta(t) = int_0^t ds / a(s), trapezoid rule on TS."""
    inv = 1 / a
    eta = np.concatenate([[0.0], np.cumsum(np.diff(TS) * (inv[1:] + inv[:-1]) / 2)])
    return eta - np.interp(0.0, TS, eta)


def penrose_points(T, X):
    """Minkowski-like (T, X) arrays -> scene points of the compactified picture."""
    U, V = np.arctan(T - X), np.arctan(T + X)
    rt, tt = (V - U) / 2, (V + U) / 2
    pts = np.zeros((len(T), 3))
    pts[:, 0], pts[:, 1] = rt, tt
    return PENROSE_ORIGIN + PENROSE_SCALE * pts


def curve(points, color, width):
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners([I_MINUS, *points, I_PLUS])  # both end at i_-+
    return c


def minkowski_curves():
    return VGroup(*[curve(penrose_points(TS, np.full_like(TS, L)), MINK_COLOR, 2)
                    for L in LS])


def gw_curves(h):
    a = scale_factor(h)
    eta = conformal_time(a)
    return VGroup(*[curve(penrose_points(eta, L / a), GW_COLOR, 3.5) for L in LS])


def null_grid():
    """Radial light rays from r = 0, every pi/12 in t~ (45 deg lines)."""
    lines = VGroup()
    for k in range(-5, 6):
        start = P(0, k * PI / 12)
        lines.add(Line(start, P(PI / 4 - k * PI / 24, PI / 4 + k * PI / 24)))   # outgoing
        lines.add(Line(start, P(PI / 4 + k * PI / 24, -PI / 4 + k * PI / 24)))  # ingoing
    return lines.set_stroke(GRID_COLOR, 1.2)


def build(self):
    self.new_slide("Example 2, Gravitational wave ST")
    rule = self.chrome[1]

    # ---- the diagram pieces ---------------------------------------------------------------
    fill = Polygon(I_MINUS, I_ZERO, I_PLUS, stroke_width=0,
                   fill_color=FILL_COLOR, fill_opacity=0.12)
    r0_edge = Line(I_MINUS, I_PLUS, color=GREY_A, stroke_width=3)
    scri_minus = Line(I_MINUS, I_ZERO, color=NULL_COLOR, stroke_width=3.5)
    scri_plus = Line(I_ZERO, I_PLUS, color=NULL_COLOR, stroke_width=3.5)
    grid = null_grid()
    mink = minkowski_curves()

    def lbl(tex, color, at, direction, buff=0.15):
        return MathTex(tex, color=color, tex_template=SCR_TEMPLATE).scale(0.7)\
            .next_to(at, direction, buff=buff)

    points = VGroup(open_point(I_ZERO, SPATIAL_COLOR), open_point(I_PLUS, TEMPORAL_COLOR),
                    open_point(I_MINUS, TEMPORAL_COLOR)).set_z_index(4)
    labels = VGroup(
        lbl("i_0", SPATIAL_COLOR, I_ZERO, RIGHT),
        lbl("i_+", TEMPORAL_COLOR, I_PLUS, UP),
        lbl("i_-", TEMPORAL_COLOR, I_MINUS, DOWN),
        lbl(r"\mathscr{I}^+", NULL_COLOR, scri_plus.point_from_proportion(0.6), UR, buff=0.08),
        lbl(r"\mathscr{I}^-", NULL_COLOR, scri_minus.point_from_proportion(0.4), DR, buff=0.08),
    )

    # ---- 1) the TT metric + the Minkowski diagram ---------------------------------------------
    metric = MathTex(
        r"ds^2 = -dt^2 + (1 + h_+)\,dx^2 + (1 - h_+)\,dy^2 + 2h_\times\,dx\,dy + dz^2"
    ).scale(EQ_SCALE)
    profile = MathTex(r"h_{+,\times} = h_{+,\times}(t - z)", color=MUTED).scale(EQ_SCALE * 0.85)
    top = VGroup(metric, profile).arrange(DOWN, buff=0.15)
    top.next_to(rule, DOWN, buff=0.4).set_x(COL_X)
    self.play(Write(metric), FadeIn(profile), run_time=2)
    self.play(FadeIn(fill), Create(r0_edge), Create(scri_minus), Create(scri_plus),
              Create(grid, lag_ratio=0.02), run_time=1.5)
    self.play(Create(mink, lag_ratio=0.15), FadeIn(points), FadeIn(labels), run_time=2)

    # ---- 2) arrow down to the compactified metric ---------------------------------------------
    self.next_slide()
    arrow = Arrow(UP * 0.35, DOWN * 0.35, buff=0, color=ACCENT, stroke_width=5)
    arrow.next_to(top, DOWN, buff=0.2).set_x(COL_X)
    how = VGroup(
        MathTex(r"y = z = 0,\ h_+ = h \sin\omega t,\ h_\times = 0", color=MUTED),
        MathTex(r"\eta = \textstyle\int dt/a,\ \ \tan\tilde{U} = \eta - x,\ "
                r"\tan\tilde{V} = \eta + x", color=MUTED),
    ).scale(0.45).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    how.next_to(arrow, RIGHT, buff=0.25)
    compact = MathTex(
        r"ds^2 = \frac{a^2(t)}{\left(2\cos\tilde{U}\cos\tilde{V}\right)^{2}}"
        r"\left(-4\, d\tilde{U}\, d\tilde{V}\right),"
        r"\qquad a^2 = 1 + h\sin\omega t"
    ).scale(EQ_SCALE)
    compact.next_to(arrow, DOWN, buff=0.2).set_x(COL_X)
    self.play(GrowArrow(arrow), FadeIn(how))
    self.play(Write(compact), run_time=1.8)

    # ---- 3) what is drawn: Minkowski curves and light rays -----------------------------------
    self.next_slide()

    def key_row(swatch, text):
        t = Tex(text, tex_environment="flushleft").scale(TXT_SCALE)
        return VGroup(swatch, t).arrange(RIGHT, buff=0.3)

    def swatch(color, width):
        return Line(ORIGIN, RIGHT * 0.55, color=color, stroke_width=width)

    rows = VGroup(
        key_row(swatch(MINK_COLOR, 2.5),
                r"Minkowski: curves $r = L$, at fixed distance $L$ from $r = 0$"),
        key_row(swatch(GREY_D, 2).rotate(PI / 4).scale(0.75),
                r"radial light rays: the same $45^\circ$ lines in both spacetimes"),
        key_row(swatch(GW_COLOR, 4),
                r"GW: points at fixed \emph{proper} distance $L = a(t)\,x$ from\\"
                r"the test mass at $x = 0$; they oscillate around $r = L$"),
    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    rows.next_to(compact, DOWN, buff=0.6).set_x(COL_X)
    text_x = max(r[1].get_left()[0] for r in rows)   # line the texts up
    for sw, t in rows:
        t.set_x(text_x, direction=LEFT)
        sw.move_to([text_x - 0.3 - 0.275, t.get_center()[1], 0])
    self.play(FadeIn(rows[0], shift=UP * 0.15))
    self.play(FadeIn(rows[1], shift=UP * 0.15))

    # ---- 4) switch the wave on: h from 0 to H_MAX -----------------------------------------------
    self.next_slide()
    h = ValueTracker(0.0)
    gw = always_redraw(lambda: gw_curves(h.get_value()))
    h_lbl = MathTex(r"h = ", color=GW_COLOR).scale(0.6)
    h_num = DecimalNumber(0, num_decimal_places=2, color=GW_COLOR).scale(0.6)
    h_row = VGroup(h_lbl, h_num).arrange(RIGHT, buff=0.1)
    h_row.next_to(I_ZERO, RIGHT, buff=0.25).shift(DOWN * 1.8)
    h_num.add_updater(lambda m: m.set_value(h.get_value()))
    self.add(gw)
    self.bring_to_front(points)
    self.play(FadeIn(rows[2], shift=UP * 0.15), FadeIn(h_row))
    self.play(h.animate.set_value(H_MAX), run_time=3, rate_func=smooth)
    gw.clear_updaters()
    h_num.clear_updaters()
