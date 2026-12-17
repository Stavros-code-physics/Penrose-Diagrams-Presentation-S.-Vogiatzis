"""Slide 8: conformal maps of spacetime keep light cones as light cones.

Clicks:
  1) (x, t) spacetime grid, an event P with its light cone, events A, B, C
     (timelike, null, spacelike from P)
  2) a conformal map (u, v) -> (U(u), V(v)) is applied: the grid bends, the
     light rays stay straight 45 deg lines, A/B/C keep their causal relation to P
  3) why: light rays map to light rays; locally the map is a boost x rescaling
  4) conclusion: light cones remain light cones

The map acts on the null coordinates u = t - x, v = t + x separately, with
U', V' > 0. Then -dU dV = U'V' (-du dv), i.e. the new metric is the old one
times a positive factor, which is what makes it conformal.
"""

import numpy as np
from manim import *
from theme import *

GRID_COLOR = GREY_D
AXIS_COLOR = GREY_A
CONE_COLOR = YELLOW          # same colours as the causal-structure slide
TIMELIKE_COLOR = BLUE_C
NULL_COLOR = YELLOW
SPACELIKE_COLOR = RED_C
FRAME_COLOR = WHITE          # the constant-x / constant-t lines through P
MARK_COLOR = ACCENT

# ---- spacetime region (c = 1) ----------------------------------------------
L = 1.25                     # region is -L <= x, t <= L
STEP = 0.25
P = np.array([-0.5, -0.25])  # (x, t) of the event with the light cone (on grid lines)
EVENTS = [                   # offsets (dx, dt) from P
    ((0.15, 0.95), TIMELIKE_COLOR, "A", LEFT),    # inside the future cone
    ((0.8, 0.8), NULL_COLOR, "B", RIGHT),         # on the cone
    ((1.3, 0.45), SPACELIKE_COLOR, "C", DOWN),    # outside the cone
]

# ---- the conformal map, on null coordinates ------------------------------
A_AMP, K, PHASE = 0.4, 1.6, 2.6   # A_AMP * K < 1 keeps U', V' > 0


def U(u):
    return u + A_AMP * np.sin(K * u)


def V(v):
    return v + A_AMP * np.sin(K * v + PHASE)


def mapped_xt(x, t):
    u, v = t - x, t + x
    Uu, Vv = U(u), V(v)
    return (Vv - Uu) / 2, (Uu + Vv) / 2


# ---- scene placement ---------------------------------------------------------
PIC_CENTER = LEFT * 3.0 + DOWN * 0.45  # left half: the picture
TEXT_X = 0.6                           # right half: left edge of the text column
SCALE = 2.1                            # scene units per unit of x, t (original)
PIC_SIZE = 2 * L * SCALE               # the mapped picture is fitted to this size


def _fit_mapped():
    """Centre and uniform scale so the mapped region fits where the original was.

    A uniform scale + shift is itself conformal, so this does not affect the point.
    """
    s = np.linspace(-L, L, 200)
    edge = [(a, b) for a in s for b in (-L, L)] + [(b, a) for a in s for b in (-L, L)]
    pts = np.array([mapped_xt(x, t) for x, t in edge])
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    return (lo + hi) / 2, PIC_SIZE / max(hi - lo)


MAP_CENTER, MAP_SCALE = _fit_mapped()


def S(x, t):
    """(x, t) -> scene point, original picture."""
    return PIC_CENTER + SCALE * np.array([x, t, 0.0])


def S_inv(p):
    q = (p - PIC_CENTER) / SCALE
    return q[0], q[1]


def M(x, t):
    """(x, t) -> scene point, after the conformal map."""
    X, T = mapped_xt(x, t)
    return PIC_CENTER + MAP_SCALE * np.array([X - MAP_CENTER[0], T - MAP_CENTER[1], 0.0])


def apply_map(p):
    return M(*S_inv(p))


# ---- drawing helpers -----------------------------------------------------------
def xt_line(a, b, color, width=2.0, n=60):
    return Line(S(*a), S(*b), color=color, stroke_width=width).insert_n_curves(n)


def clip_to_box(poly):
    """Clip a convex polygon given as (x, t) points to the box |x|, |t| <= L."""
    def clip(pts, axis, sign):
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            cur_in, prev_in = sign * cur[axis] <= L, sign * prev[axis] <= L
            if cur_in != prev_in:
                s = (sign * L - prev[axis]) / (cur[axis] - prev[axis])
                out.append(prev + s * (cur - prev))
            if cur_in:
                out.append(cur)
        return out
    pts = [np.array(p, dtype=float) for p in poly]
    for axis in (0, 1):
        for sign in (1, -1):
            pts = clip(pts, axis, sign)
    return pts


def dense_region(poly, color, opacity, n=40):
    """Filled region with many vertices, so that it bends smoothly under the map."""
    pts = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        pts += [S(*(a + s * (b - a))) for s in np.linspace(0, 1, n, endpoint=False)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


def ray_end(direction):
    """Where the ray from P along (dx, dt) leaves the box."""
    d = np.array(direction, dtype=float)
    s = min((np.sign(di) * L - pi) / di for pi, di in zip(P, d) if di != 0)
    return P + s * d


def angle_mark(p, size=0.45):
    """Dashed vertical reference at p and the 45 deg arc to the future light ray."""
    ref = DashedLine(p, p + 1.6 * size * UP, color=MARK_COLOR, stroke_width=3,
                     dash_length=0.06)
    arc = Arc(radius=size, start_angle=PI / 4, angle=PI / 4, arc_center=p,
              color=MARK_COLOR, stroke_width=4)
    label = MathTex(r"45^\circ", color=MARK_COLOR).scale(0.55)
    label.move_to(p + 1.75 * size * np.array([np.cos(3 * PI / 8), np.sin(3 * PI / 8), 0]))
    label.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.04)
    return VGroup(ref, arc, label).set_z_index(6)


def event_dots(where):
    """P and the events A, B, C, placed with `where` = S (original) or M (mapped)."""
    p_dot = Dot(where(*P), color=WHITE, radius=0.08)
    # below P, in the gap between the past light ray and the line x = const
    p_lbl = MathTex("P").scale(0.65).move_to(where(*P) + 0.42 * np.array([-0.38, -0.92, 0]))
    p_lbl.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.03)
    group = VGroup(VGroup(p_dot, p_lbl))
    for offset, color, name, direction in EVENTS:
        dot = Dot(where(*(P + np.array(offset))), color=color, radius=0.08)
        lbl = MathTex(name, color=color).scale(0.65).next_to(dot, direction, buff=0.1)
        lbl.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.03)
        group.add(VGroup(dot, lbl))
    return group.set_z_index(7)


def axis_labels(where):
    """t and x labels just beyond the ends of the axes, along their direction."""
    labels = VGroup()
    for name, end, before in (("x", (L, 0), (L - 0.05, 0)), ("t", (0, L), (0, L - 0.05))):
        tip, back = where(*end), where(*before)
        d = (tip - back) / np.linalg.norm(tip - back)
        labels.add(MathTex(name, color=AXIS_COLOR).scale(0.75).move_to(tip + 0.3 * d))
    return labels


def text_line(tex, color=TEXT_COLOR, scale=0.62):
    t = Tex(tex, color=color).scale(scale)
    return t.set_x(TEXT_X, direction=LEFT)


def build(self):
    self.new_slide("Conformal Maps Keep Light Cones")

    # ---- 1) spacetime grid, light cone at P, events ---------------------------
    vals = np.arange(-L, L + 1e-9, STEP)
    grid = VGroup(
        *[xt_line((x, -L), (x, L), GRID_COLOR) for x in vals if abs(x) > 1e-9],
        *[xt_line((-L, t), (L, t), GRID_COLOR) for t in vals if abs(t) > 1e-9],
    )
    axes = VGroup(xt_line((-L, 0), (L, 0), AXIS_COLOR, 3),
                  xt_line((0, -L), (0, L), AXIS_COLOR, 3))
    # the grid lines through P: they will tilt under the map, the cone won't
    frame = VGroup(xt_line(P + (0, -0.5), P + (0, 0.5), FRAME_COLOR, 4),
                   xt_line(P + (-0.5, 0), P + (0.5, 0), FRAME_COLOR, 4)).set_z_index(2)

    rays = VGroup(*[
        xt_line(ray_end((-dx, -dt)), ray_end((dx, dt)), CONE_COLOR, 4)
        for dx, dt in ((1, 1), (-1, 1))
    ]).set_z_index(3)
    big = 4 * L  # triangles larger than the box, then clipped to it
    future = dense_region(clip_to_box([P, P + (-big, big), P + (big, big)]), CONE_COLOR, 0.15)
    past = dense_region(clip_to_box([P, P + (big, -big), P + (-big, -big)]), CONE_COLOR, 0.15)
    cones = VGroup(future, past).set_z_index(-1)

    x_t_labels = axis_labels(S)
    events = event_dots(S)
    mark = angle_mark(S(*P))

    self.play(
        LaggedStart(*[Create(l) for l in grid], lag_ratio=0.03),
        Create(axes),
        run_time=2,
    )
    self.play(FadeIn(x_t_labels), FadeIn(events[0]), Create(frame))
    self.play(GrowFromPoint(rays, S(*P)), FadeIn(cones), run_time=1.5)
    self.play(FadeIn(mark, scale=1.3))
    self.play(LaggedStart(*[FadeIn(e, scale=1.5) for e in events[1:]], lag_ratio=0.3))

    # ---- 2) apply the conformal map ---------------------------------------------
    self.next_slide()
    null_coords = MathTex(r"u = t - x, \qquad v = t + x", color=MUTED).scale(0.7)
    the_map = MathTex(r"(u,\, v) \;\rightarrow\; \big(U(u),\, V(v)\big)").scale(0.85)
    positive = MathTex(r"U',\, V' > 0", color=MUTED).scale(0.65)
    map_text = VGroup(null_coords, the_map, positive).arrange(DOWN, buff=0.25,
                                                              aligned_edge=LEFT)
    map_text.next_to(self.chrome[1], DOWN, buff=0.55).set_x(TEXT_X, direction=LEFT)

    self.play(FadeIn(map_text, shift=UP * 0.2))
    self.play(
        ApplyPointwiseFunction(apply_map, VGroup(grid, axes, frame, rays, cones)),
        Transform(x_t_labels, axis_labels(M)),
        Transform(events, event_dots(M)),
        Transform(mark, angle_mark(M(*P))),
        run_time=3.5,
    )

    # ---- 3) why the cone survives -------------------------------------------------
    self.next_slide()
    why = VGroup(
        text_line(r"Light rays: $u, v = $ const $\;\rightarrow\; U, V = $ const"),
        text_line(r"$\Rightarrow$ still straight lines at $45^\circ$"),
    ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    local = VGroup(
        text_line(r"Near $P$: a \emph{boost} $\times$ a rescaling"),
        text_line(r"(the Euclidean case: a rotation $\times$ a rescaling)", MUTED, 0.55),
    ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    VGroup(why, local).arrange(DOWN, buff=0.45, aligned_edge=LEFT)\
        .next_to(map_text, DOWN, buff=0.55, aligned_edge=LEFT)

    self.play(FadeIn(why, shift=UP * 0.2))
    self.play(Indicate(rays, color=WHITE, scale_factor=1.0))
    self.play(FadeIn(local, shift=UP * 0.2), Indicate(frame, color=ACCENT, scale_factor=1.0))

    # ---- 4) conclusion ----------------------------------------------------------------
    self.next_slide()
    conclusion = VGroup(
        Tex(r"\textbf{Light cones remain light cones}", color=ACCENT).scale(0.7),
        Tex(r"$A, B, C$ stay timelike, null, spacelike from $P$", color=MUTED).scale(0.52),
    ).arrange(DOWN, buff=0.2)
    conclusion.next_to(local, DOWN, buff=0.6).set_x(TEXT_X, direction=LEFT)
    box = SurroundingRectangle(conclusion, color=ACCENT, buff=0.25, corner_radius=0.1)
    self.play(Write(conclusion[0]), run_time=1.2)
    self.play(FadeIn(conclusion[1]), Create(box))
