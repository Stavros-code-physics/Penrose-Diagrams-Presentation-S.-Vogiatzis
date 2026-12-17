"""Slide 17: timelike geodesics of Schwarzschild on the Penrose diagram.

The orbits are computed in mathematica/schwarzschild_geodesics.nb (the integrator
of Problem set 8, Geodesics.wl) and read from the CSV files it exports:
columns tau, r, r~, t~, sampled uniformly in proper time tau. M = 1, L^2 = 13.5.

Each orbit is animated on the Penrose diagram (left) and, at the same proper
time, as a point moving in the effective potential (right).

Clicks:
  1) the Penrose diagram and V_eff(r)
  2) the unstable orbit: E^2 just above the barrier, falls through r = 2M into r = 0
  3) the stable orbit: E^2 below the barrier, trapped between r_min and r_max;
     on the diagram it stays in that band and ends at i+, while in V_eff it keeps
     oscillating
"""

from pathlib import Path

import numpy as np
from manim import *
from theme import *

from slide_content.s16_schwarzschild_kruskal import c_of_r, penrose_diagram, V_GRID

DATA = Path(__file__).resolve().parent.parent / "mathematica"
UNSTABLE = np.loadtxt(DATA / "schw_geodesic_unstable.csv", delimiter=",")
STABLE = np.loadtxt(DATA / "schw_geodesic_stable.csv", delimiter=",")
_params = np.loadtxt(DATA / "schw_geodesic_params.csv", delimiter=",", skiprows=1)
L2, E2_UNSTABLE, E2_STABLE, R_MIN, R_MAX, TAU_PERI = _params

CENTER = np.array([-3.45, -0.35, 0.0])
SCALE = 2.05

UNSTABLE_COLOR = "#e05fa0"
STABLE_COLOR = "#3fc1b0"
POT_COLOR = ACCENT

R_RANGE = (2.5, 20.0)
V_RANGE = (0.445, 0.47)


def P(rt, tt):
    return CENTER + SCALE * np.array([rt, tt, 0.0])


def veff(r):
    return 0.5 * (1 - 2 / r) * (1 + L2 / r ** 2)


def r_curve_points(r):
    """Penrose points of r = const in region I, from i- to i+."""
    u = np.arctan(c_of_r(r) / np.tan(V_GRID))
    return [P((v - uu) / 2, (v + uu) / 2) for uu, v in zip(u, V_GRID)]


def build(self):
    self.new_slide("Schwarzschild geodesics")

    # ---- 1) the diagram and the effective potential -------------------------------------------
    diagram = penrose_diagram(CENTER, SCALE, r_out=(2.5, 3.0, 4.0, 6.0))
    axes = Axes(
        x_range=[R_RANGE[0], R_RANGE[1], 2.5], y_range=[V_RANGE[0], V_RANGE[1], 0.005],
        x_length=5.4, y_length=3.0, tips=False,
        axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False},
    ).move_to([3.5, 0.45, 0])
    x_lbl = MathTex("r/M").scale(0.55).next_to(axes.x_axis.get_end(), RIGHT, buff=0.15)
    y_lbl = MathTex(r"V_{\rm eff}(r)").scale(0.55).next_to(axes.y_axis.get_end(), UP, buff=0.12)
    ticks = VGroup(*[MathTex(str(v)).scale(0.45).next_to(axes.c2p(v, V_RANGE[0]), DOWN, buff=0.12)
                     for v in (5, 10, 15, 20)])
    r_lo = 3.35  # V_eff drops below the plotted range for smaller r
    pot = axes.plot(veff, x_range=[r_lo, R_RANGE[1]], color=POT_COLOR, stroke_width=3)
    l_lbl = MathTex(r"L^2 = 13.5\, M^2", color=MUTED).scale(0.55)\
        .next_to(axes.c2p(R_RANGE[1], V_RANGE[1]), DL, buff=0.1)
    self.play(FadeIn(diagram), run_time=1.5)
    self.play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), FadeIn(ticks), run_time=1)
    self.play(Create(pot), FadeIn(l_lbl), run_time=1.5)

    def animate_orbit(data, e2, color, run_time):
        """Dot + trail on the diagram and a dot on the energy line, driven by tau."""
        tau = ValueTracker(0)
        n = len(data)

        def idx():
            return min(tau.get_value(), n - 1)

        def penrose_point():
            i = idx()
            j = int(i)
            k = min(j + 1, n - 1)
            f = i - j
            rt = (1 - f) * data[j, 2] + f * data[k, 2]
            tt = (1 - f) * data[j, 3] + f * data[k, 3]
            return P(rt, tt)

        def r_now():
            i = idx()
            return np.interp(i, np.arange(n), data[:, 1])

        trail = always_redraw(lambda: VMobject(color=color, stroke_width=4).set_points_as_corners(
            [P(a, b) for a, b in data[: max(int(idx()) + 1, 2), 2:4]] + [penrose_point()]))
        dot = always_redraw(lambda: Dot(penrose_point(), radius=0.07, color=color).set_z_index(5))

        def pot_dot():
            r = r_now()
            d = Dot(axes.c2p(np.clip(r, R_RANGE[0], R_RANGE[1]), e2 / 2), radius=0.08, color=color)
            return d.set_opacity(1 if r >= R_RANGE[0] else 0)

        pdot = always_redraw(pot_dot)
        self.add(trail, dot, pdot)
        self.play(tau.animate.set_value(n - 1), run_time=run_time, rate_func=linear)
        for m in (trail, dot, pdot):
            m.clear_updaters()
        return VGroup(trail, dot, pdot)

    def caption(text, color):
        t = Tex(text, tex_environment="flushleft").scale(0.47)
        bar = Line(ORIGIN, RIGHT * 0.45, color=color, stroke_width=5)
        return VGroup(bar, t).arrange(RIGHT, buff=0.25)

    # ---- 2) the unstable orbit -------------------------------------------------------------------
    self.next_slide()
    e_un = DashedLine(axes.c2p(R_RANGE[0], E2_UNSTABLE / 2), axes.c2p(R_RANGE[1], E2_UNSTABLE / 2),
                      color=UNSTABLE_COLOR, stroke_width=2.5, dash_length=0.08)
    cap_un = caption(r"Unstable: on top of the barrier ($r = 4.5M$), kicked\\"
                     r"inward; crosses $r = 2M$ and ends on $r = 0$", UNSTABLE_COLOR)
    cap_un.next_to(axes, DOWN, buff=0.55).align_to(axes, LEFT)
    self.play(Create(e_un), FadeIn(cap_un, shift=UP * 0.15))
    unstable = animate_orbit(UNSTABLE, E2_UNSTABLE, UNSTABLE_COLOR, run_time=5)

    # ---- 3) the stable orbit ---------------------------------------------------------------------
    self.next_slide()
    band = Polygon(*r_curve_points(R_MIN), *reversed(r_curve_points(R_MAX)),
                   stroke_width=0, fill_color=STABLE_COLOR, fill_opacity=0.25)
    e_st = DashedLine(axes.c2p(R_MIN, E2_STABLE / 2), axes.c2p(R_MAX, E2_STABLE / 2),
                      color=STABLE_COLOR, stroke_width=2.5, dash_length=0.08)
    turn = VGroup(*[MathTex(s, color=STABLE_COLOR).scale(0.45)
                    .next_to(axes.c2p(r, E2_STABLE / 2), UP, buff=0.12)
                    for s, r in ((r"r_{\min}", R_MIN), (r"r_{\max}", R_MAX))])
    cap_st = caption(r"Stable: below the barrier, trapped between\\"
                     r"$r_{\min}$ and $r_{\max}$; oscillates forever, ends at $i_+$", STABLE_COLOR)
    cap_st.next_to(cap_un, DOWN, buff=0.3).align_to(cap_un, LEFT)
    self.play(unstable[1].animate.set_opacity(0.4), unstable[0].animate.set_stroke(opacity=0.4),
              FadeIn(band), Create(e_st), FadeIn(turn), FadeIn(cap_st, shift=UP * 0.15))
    animate_orbit(STABLE, E2_STABLE, STABLE_COLOR, run_time=25)
