"""Slide 19: the maximal analytic extension of Reissner-Nordstrom (Fig. 5 of the RN notes).

No header or footer: the diagram is zoomed in to about one period, and its top and
bottom run off the screen (the tower continues in both directions). Q = 0.6M, as on
slide 18, whose r_+ patch code is reused here.

Layout (notes, "Step 4: gluing"), in (r~, t~) measured from the middle of the slide:
    r_+ patches centred at (0, +-pi/2)         regions I, II, III, IV, drawn with the r_+ chart
    r_- patches centred at (0, 0), (0, +-pi)   triangles r < r_-, drawn with the r_- chart
    the singularity r = 0 is the pair of vertical lines r~ = +-pi/4 (timelike)
The figure's two periods, t~ in [-5pi/4, 5pi/4], are drawn; the slide is zoomed in to
about one of them (VIEW_SPAN, VIEW_CENTER).

r_- chart: r = const < r_- at U_- V_- = -tan^2(k pi/16), k = 1, 2, 3 (purple), and the
lines t = const are straight lines through the patch centre (light grey).

Clicks:
  1) the r_+ patches are drawn (horizons, null infinity, inner horizons, curves), then
     the r_- patches (the timelike singularity r = 0 and the regions r < r_-)
  2) the diagram moves to the left; "Let's track a timelike observer." top right
  3) an observer O with a small light cone appears in region I; then, with no more
     clicks, the diagram scrolls down while O moves sideways along its worldline,
     tracing it out, and the texts fade in TEXT_GAP = 7 s apart:
        7 s   "Remember, timelike observers always move inside their local light cone."
       14 s   "If the curvature near the horizons is not too extreme, they can keep
               crossing them forever!"
       21 s   "Thank you for your attention!"
     After that the motion loops until the end of the talk (this is the last slide).

The observer's worldline, relative to the diagram (t~ measured as above):
    r~(t~) = PATH_B cos(2 (t~ - pi/2)),   |dr~/dt~| <= 2 PATH_B < 1: timelike
It starts in I at t~ = pi/2, crosses H^+ into the black hole II, crosses the middle of II
and the inner horizon r_- into the left region r < r_-, crosses the middle of the white
hole IV' and comes out in region I' of the next universe, one period (pi) higher, at the
same place in its block. On screen, O stays at the same height and only moves sideways;
the diagram scrolls down.

Seamless looping: the diagram and the worldline are periodic in t~ with period pi, so
each segment after the first scrolls exactly one period and ends on the picture it
started with. The trail is drawn from below the bottom of the screen up to O, so it
looks the same at both ends too. The first period starts the trail at O instead.
Extra patches are drawn above the figure's two periods so that the screen
never runs out of diagram while it scrolls.
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s13_minkowski_infinities import NULL_COLOR, SPATIAL_COLOR, TEMPORAL_COLOR
from slide_content.s16_schwarzschild_kruskal import GRID_COLOR, HORIZON_COLOR, R_COLOR, SING_COLOR
from slide_content.s18_charged_black_hole import (
    INNER_COLOR, P_INSIDE, P_plus, Patch, R_CURVES, R_P, R_IN_COLOR, T_CURVES, V_FINE,
    lbl, region_label,
)

# Zoom: VIEW_SPAN of t~ fills the slide height, centred on t~ = VIEW_CENTER.
# About one period (pi), centred on the upper r_+ patch; the rest runs off the screen.
VIEW_SPAN = 1.2 * PI
VIEW_CENTER = PI / 2
SCALE = config.frame_height / VIEW_SPAN
MIDDLE = np.array([0.0, -SCALE * VIEW_CENTER, 0.0])   # scene point of (r~, t~) = (0, 0)
LABEL_SCALE = 1.55                            # size of all labels (1 = as on slide 18)
R_LESS_COLOR = "#a07fd8"                     # r = const < r_- (purple, as in the notes)
P_LESS = [-np.tan(k * PI / 16) ** 2 for k in (1, 2, 3)]
RAYS = [np.exp(k) for k in T_CURVES]         # slopes of the t = const lines in the r_- chart

PLUS_CENTERS = (-PI / 2, PI / 2, 3 * PI / 2, 5 * PI / 2)   # t~ of the r_+ patches drawn
MINUS_CENTERS = (0, PI, 2 * PI)                            # t~ of the r_- patches drawn

# ---- the observer (clicks 2-5) -----------------------------------------------------------
SHIFT_LEFT = 2.85            # how far the diagram moves left
PATH_B = 0.4                 # worldline r~(t~) = B cos(2 (t~ - pi/2)); slope <= 2B = 0.8 < 1
T_START = PI / 2             # t~ where O starts (in region I)
LOOP_TIME = 10.0             # seconds per period of scrolling
CONE_SIZE = 0.45             # half-height of the light cone at O
OBSERVER_COLOR = WHITE
TRAIL_COLOR = WHITE
TEXT_GAP = 7.0               # seconds between one text and the next, once O moves
FADE_TIME = 1.2              # how long each text takes to fade in
THANKS_Y = -2.3              # height of "Thank you for your attention!"
TEXT_SCALE = 0.6             # the two remarks under "Let's track a timelike observer."


def path_r(tt):
    return PATH_B * np.cos(2 * (tt - PI / 2))


def D(rt, tt):
    return MIDDLE + SCALE * np.array([rt, tt, 0.0])


def polyline(points, color, width):
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners(points)
    return c


# ---- one r_+ patch: regions I, II, III, IV ------------------------------------------------
def plus_patch(tc):
    pt = Patch(D(0, tc), SCALE)
    c = pt.UV(0, 0)
    corners = {   # name: (U~, V~)
        "r_ip": (0, PI / 2), "r_im": (-PI / 2, 0), "r_i0": (-PI / 2, PI / 2),
        "l_ip": (PI / 2, 0), "l_im": (0, -PI / 2), "l_i0": (PI / 2, -PI / 2),
        "top": (PI / 2, PI / 2), "bottom": (-PI / 2, -PI / 2),
    }
    k = {name: pt.UV(*uv) for name, uv in corners.items()}

    fills = VGroup(
        Polygon(c, k["r_im"], k["r_i0"], k["r_ip"]), Polygon(c, k["l_im"], k["l_i0"], k["l_ip"]),
    ).set_stroke(width=0).set_fill(ACCENT, 0.1)
    fills.add(*VGroup(Polygon(c, k["r_ip"], k["top"], k["l_ip"]),
                      Polygon(c, k["r_im"], k["bottom"], k["l_im"]))
              .set_stroke(width=0).set_fill(GREY_E, 0.35))

    grid, curves = VGroup(), VGroup()
    for flip in (False, True):          # I (flip=False) and its mirror image III
        ends = (k["l_im"], k["l_ip"], k["l_i0"]) if flip else (k["r_im"], k["r_ip"], k["r_i0"])
        for r in R_CURVES:
            curves.add(pt.curve(np.arctan(P_plus(r * R_P) / np.tan(V_FINE)),
                                V_FINE, ends[0], ends[1], R_COLOR, 2.5, flip_r=flip))
        for t in T_CURVES:
            grid.add(pt.curve(np.arctan(-np.tan(V_FINE) * np.exp(-t)), V_FINE, c, ends[2],
                              GRID_COLOR, 1.2, flip_r=flip))
    for flip in (False, True):          # II (flip=False) and its mirror image IV
        a, b = (k["l_im"], k["r_im"]) if flip else (k["l_ip"], k["r_ip"])
        for p in P_INSIDE:
            curves.add(pt.curve(np.arctan(p / np.tan(V_FINE)), V_FINE, a, b, R_IN_COLOR, 1.6,
                                flip_t=flip))
        for t in T_CURVES:
            grid.add(pt.curve(np.arctan(np.tan(V_FINE) * np.exp(-t)), V_FINE, c,
                              k["bottom"] if flip else k["top"], GRID_COLOR, 1.2, flip_t=flip))

    horizons = VGroup(Line(k["l_im"], k["r_ip"]), Line(k["r_im"], k["l_ip"]))\
        .set_stroke(HORIZON_COLOR, 3.5).set_z_index(2)
    scri = VGroup(Line(k["r_im"], k["r_i0"]), Line(k["r_i0"], k["r_ip"]),
                  Line(k["l_im"], k["l_i0"]), Line(k["l_i0"], k["l_ip"]))\
        .set_stroke(NULL_COLOR, 3).set_z_index(2)

    labels = VGroup(
        lbl("i_0", SPATIAL_COLOR, k["r_i0"], RIGHT, buff=0.1, scale=0.6 * LABEL_SCALE),
        lbl("i_0", SPATIAL_COLOR, k["l_i0"], LEFT, buff=0.1, scale=0.6 * LABEL_SCALE),
        lbl(r"\mathscr{I}^+", NULL_COLOR, pt.UV(-PI / 4, PI / 2), UR, buff=0.08, scale=0.55 * LABEL_SCALE),
        lbl(r"\mathscr{I}^-", NULL_COLOR, pt.UV(-PI / 2, PI / 4), DR, buff=0.08, scale=0.55 * LABEL_SCALE),
        lbl(r"\mathscr{I}^+", NULL_COLOR, pt.UV(PI / 2, -PI / 4), UL, buff=0.08, scale=0.55 * LABEL_SCALE),
        lbl(r"\mathscr{I}^-", NULL_COLOR, pt.UV(PI / 4, -PI / 2), DL, buff=0.08, scale=0.55 * LABEL_SCALE),
    )
    regions = VGroup(*[region_label(n, pt.D(*p)).scale(0.85 * LABEL_SCALE) for n, p in
                       (("I", (0.95, 0)), ("III", (-0.95, 0)), ("II", (0, 0.45)), ("IV", (0, -0.45)))])
    return fills, grid, curves, horizons, scri, labels, regions


# ---- one r_- patch: the triangles r < r_- and the singularity --------------------------------
def minus_patch(tc, open_side=0):
    """r_- patch centred at t~ = tc. open_side = +1 / -1: also draw the t = const lines of
    the quadrant above / below the centre, which runs off the top / bottom of the slide."""
    pt = Patch(D(0, tc), SCALE)

    def clipped(u, v, flip_r=False, flip_t=False, color=GRID_COLOR, width=1.2):
        rt, tt = (v - u) / 2, (v + u) / 2
        rt, tt = (-rt if flip_r else rt), (-tt if flip_t else tt)
        keep = (np.abs(rt) <= PI / 4 + 1e-9) & (np.abs(tt) <= PI / 4 + 1e-9)
        return polyline([pt.D(0, 0), *[pt.D(a, b) for a, b in zip(rt[keep], tt[keep])]],
                        color, width)

    grid, curves = VGroup(), VGroup()
    for flip in (False, True):          # right triangle and its mirror image
        for p in P_LESS:
            curves.add(pt.curve(np.arctan(p / np.tan(V_FINE)), V_FINE,
                                pt.D(-PI / 4 if flip else PI / 4, -PI / 4),
                                pt.D(-PI / 4 if flip else PI / 4, PI / 4),
                                R_LESS_COLOR, 2.2, flip_r=flip))
        for lam in RAYS:
            grid.add(clipped(np.arctan(-np.tan(V_FINE) / lam), V_FINE, flip_r=flip))
    if open_side:
        for lam in RAYS:
            grid.add(clipped(np.arctan(np.tan(V_FINE) / lam), V_FINE, flip_t=open_side < 0))

    inner = VGroup(Line(pt.D(-PI / 4, -PI / 4), pt.D(PI / 4, PI / 4)),
                   Line(pt.D(-PI / 4, PI / 4), pt.D(PI / 4, -PI / 4)))\
        .set_stroke(INNER_COLOR, 3.5).set_z_index(2)
    sing = VGroup(Line(pt.D(PI / 4, -PI / 4), pt.D(PI / 4, PI / 4)),
                  Line(pt.D(-PI / 4, -PI / 4), pt.D(-PI / 4, PI / 4)))\
        .set_stroke(SING_COLOR, 5).set_z_index(3)
    labels = VGroup(lbl("r = 0", SING_COLOR, pt.D(PI / 4, 0), RIGHT, buff=0.15, scale=0.55 * LABEL_SCALE),
                    lbl("r = 0", SING_COLOR, pt.D(-PI / 4, 0), LEFT, buff=0.15, scale=0.55 * LABEL_SCALE))
    return grid, curves, inner, sing, labels


def light_cone(p):
    """Small double light cone at the scene point p: 45 degree rays, shaded inside."""
    h = CONE_SIZE
    rays = VGroup(Line(p + h * (DL), p + h * (UR)), Line(p + h * (DR), p + h * (UL)))\
        .set_stroke(NULL_COLOR, 3)
    fills = VGroup(Polygon(p, p + h * UL, p + h * UR), Polygon(p, p + h * DL, p + h * DR))\
        .set_stroke(width=0).set_fill(NULL_COLOR, 0.18)
    return fills, rays


def build(self):
    self.new_slide()        # no title: no header, rule or footer on this slide

    plus = [plus_patch(tc) for tc in PLUS_CENTERS]
    minus = [minus_patch(tc, open_side=1 if tc == MINUS_CENTERS[-1] else 0)
             for tc in MINUS_CENTERS]

    def part(patches, i):
        return VGroup(*[p[i] for p in patches])

    # ---- 1) the r_+ patches ------------------------------------------------------------------
    self.play(FadeIn(part(plus, 0)), Create(part(plus, 3)), Create(part(plus, 4)),
              Create(part(minus, 2)), run_time=1.5)
    self.play(Create(part(plus, 1), lag_ratio=0.02), Create(part(plus, 2), lag_ratio=0.05),
              run_time=2.5)
    self.play(FadeIn(part(plus, 5)), FadeIn(part(plus, 6)))

    #         the r_- patches: r = 0 and the regions r < r_-
    self.play(Create(part(minus, 3)), run_time=1.2)
    self.play(Create(part(minus, 0), lag_ratio=0.02), Create(part(minus, 1), lag_ratio=0.1),
              FadeIn(part(minus, 4)), run_time=2.5)

    diagram = VGroup(*[m for p in plus for m in p], *[m for p in minus for m in p])

    # ---- 2) diagram to the left; the text on the right ----------------------------------------
    self.next_slide()
    text = Tex("Let's track a timelike observer.").scale(0.75)
    right_x = (D(PI / 2, 0)[0] - SHIFT_LEFT + 0.8 + config.frame_width / 2) / 2
    text.move_to([right_x, config.frame_height / 2 - 0.8, 0])
    self.play(diagram.animate.shift(LEFT * SHIFT_LEFT), run_time=1.5)
    self.play(FadeIn(text, shift=DOWN * 0.2))

    # ---- 3) the observer O and its light cone; then it moves and traces its worldline ---------
    self.next_slide(auto_next=True)          # what follows starts by itself
    x_axis = D(0, 0)[0] - SHIFT_LEFT         # scene x of r~ = 0 after the move to the left
    y_obs = D(0, T_START)[1]                 # O stays at this height
    o_pos = np.array([x_axis + SCALE * path_r(T_START), y_obs, 0.0])
    dot = Dot(o_pos, radius=0.09, color=OBSERVER_COLOR)
    o_lbl = MathTex("O", color=OBSERVER_COLOR).scale(0.8)
    o_lbl.set_stroke(BG_COLOR, width=5, background=True)
    o_lbl.next_to(dot, RIGHT, buff=0.32)     # right: clear of the labels it passes
    cone_fill, cone_rays = light_cone(o_pos)
    observer = VGroup(cone_fill, cone_rays, dot, o_lbl).set_z_index(10)
    self.play(GrowFromCenter(dot), FadeIn(o_lbl))
    self.play(GrowFromCenter(cone_rays[0]), GrowFromCenter(cone_rays[1]), run_time=1.0)
    self.play(FadeIn(cone_fill))

    # tau = how far (in t~) the diagram has scrolled in the current period
    tau = ValueTracker(0.0)
    trail_state = {"from_start": True}       # first period: the trail starts at O
    trail_len = (y_obs + config.frame_height / 2) / SCALE + 0.2   # O to below the screen

    def observer_x(t):
        return x_axis + SCALE * path_r(t)

    observer.add_updater(lambda m: m.shift(
        RIGHT * (observer_x(T_START + tau.get_value()) - dot.get_center()[0])))

    def make_trail():
        t_now = T_START + tau.get_value()
        t_from = t_now - trail_len
        if trail_state["from_start"]:
            t_from = max(t_from, T_START)
        if t_now - t_from < 1e-3:
            return VMobject()
        ts = np.linspace(t_from, t_now, 300)
        pts = np.stack([observer_x(ts), y_obs - SCALE * (t_now - ts), np.zeros_like(ts)], axis=1)
        c = VMobject(stroke_color=TRAIL_COLOR, stroke_width=4)
        c.set_points_smoothly(pts)
        return c.set_z_index(9)

    trail = always_redraw(make_trail)
    self.add(observer, trail)

    def one_period(*extra):
        """Scroll the diagram down by one period; O moves along its worldline."""
        self.play(tau.animate(rate_func=linear).set_value(PI),
                  diagram.animate(rate_func=linear).shift(DOWN * PI * SCALE),
                  *extra, run_time=LOOP_TIME)

    def restart_period():
        """Back to the start of a period: looks exactly the same (periodicity)."""
        tau.set_value(0.0)
        diagram.shift(UP * PI * SCALE)
        trail_state["from_start"] = False

    def appear_at(mob, t0):
        """FadeIn starting t0 seconds into a one-period play, lasting FADE_TIME."""
        assert 0 <= t0 and t0 + FADE_TIME <= LOOP_TIME, "a fade must fit in one period"
        return FadeIn(mob, shift=UP * 0.15, rate_func=lambda a: smooth(
            float(np.clip((a * LOOP_TIME - t0) / FADE_TIME, 0.0, 1.0))))

    # ---- the texts: each TEXT_GAP seconds after the previous, while the motion goes on -------
    remark1 = Tex(r"Remember, timelike observers always\\move inside their local ",
                  "light cone", ".", tex_environment="flushleft").scale(TEXT_SCALE)
    remark1[1].set_color(NULL_COLOR)         # the colour of the light cones
    remark2 = Tex(r"If the curvature near the horizons\\"
                  r"is not too extreme, they can keep\\crossing them forever!",
                  tex_environment="flushleft").scale(TEXT_SCALE)
    VGroup(remark1, remark2).arrange(DOWN, buff=0.45, aligned_edge=LEFT)\
        .next_to(text, DOWN, buff=0.6).align_to(text, LEFT)
    thanks = Tex(r"\textbf{Thank you for your attention!}").scale(0.68)
    thanks_rule = Line(LEFT, RIGHT, color=ACCENT).set_width(thanks.width)
    VGroup(thanks, thanks_rule).arrange(DOWN, buff=0.25).move_to([text.get_x(), THANKS_Y, 0])

    # (time after the motion starts, text): 7 s, 14 s, 21 s
    timeline = [(TEXT_GAP * (i + 1), mob)
                for i, mob in enumerate((remark1, remark2, VGroup(thanks, thanks_rule)))]
    n_periods = int(np.ceil((timeline[-1][0] + FADE_TIME) / LOOP_TIME))

    # all of this plays without a click: periods back to back, the texts fading in on time
    self.next_slide(auto_next=True)
    for k in range(n_periods):
        if k > 0:
            restart_period()
        t_lo, t_hi = k * LOOP_TIME, (k + 1) * LOOP_TIME
        one_period(*[appear_at(mob, t - t_lo) for t, mob in timeline if t_lo <= t < t_hi])

    # then the motion loops until the end of the talk
    self.next_slide(loop=True, auto_next=True)
    restart_period()
    one_period()

    # stop the per-frame updates (no animation: the loop above is unchanged), so that the
    # trail and the observer fade out normally when the next slide clears the screen
    trail.clear_updaters()
    observer.clear_updaters()
