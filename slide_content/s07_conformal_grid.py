"""Slide 7: conformal maps preserve angles (2D grid illustration).

Clicks:
  1) a square grid forms; one grid point is marked with a right angle
  2) the conformal map w = e^z is applied: lines curve, the angle stays 90 deg
  3) zoom into the marked grid point
  4) a second conformal map is applied to the zoomed patch: still 90 deg
"""

import numpy as np
from manim import *
from theme import *

V_COLOR = ACCENT      # lines of constant x (vertical before the map)
H_COLOR = TEAL_C      # lines of constant y (horizontal before the map)
MARK_COLOR = YELLOW

# ---- domain grid (complex plane) -----------------------------------------
X_MIN, X_MAX = -1.0, 1.0
Y_MIN, Y_MAX = -1.2, 1.2   # with STEP this puts grid lines on Z0
STEP = 0.2
Z0 = 0.4 + 0.6j       # the grid point we follow and zoom into (on grid lines)

# ---- scene placement -------------------------------------------------------
PIC_CENTER = LEFT * 2.6 + DOWN * 0.4  # left half: the picture
TEXT_X = 1.2                          # right half: left edge of the text column
GRID_CENTER = PIC_CENTER   # where the undeformed grid sits
GRID_SCALE = 2.0           # scene units per unit of z
IMG_CENTER = PIC_CENTER    # where the image of the grid sits
IMG_SCALE = 1.0
IMG_OFFSET = 1.4           # roughly centres e^z of the domain


def f(z):
    """First conformal map."""
    return np.exp(z)


def df(z):
    return np.exp(z)


def S(z):
    """Complex z -> scene point of the undeformed grid."""
    return GRID_CENTER + GRID_SCALE * np.array([z.real, z.imag, 0.0])


def S_inv(p):
    q = (p - GRID_CENTER) / GRID_SCALE
    return q[0] + 1j * q[1]


def F(z):
    """Complex z -> scene point of the mapped grid."""
    w = IMG_SCALE * (f(z) - IMG_OFFSET)
    return IMG_CENTER + np.array([w.real, w.imag, 0.0])


def grid_line(za, zb, color, width=2.5):
    line = Line(S(za), S(zb), color=color, stroke_width=width)
    return line.insert_n_curves(60)


def make_grid(x_vals, y_vals, x_rng, y_rng, width=2.5):
    vert = VGroup(*[grid_line(x + 1j * y_rng[0], x + 1j * y_rng[1], V_COLOR, width)
                    for x in x_vals])
    horiz = VGroup(*[grid_line(x_rng[0] + 1j * y, x_rng[1] + 1j * y, H_COLOR, width)
                     for y in y_vals])
    return VGroup(vert, horiz)


def to_unit(angle):
    return np.array([np.cos(angle), np.sin(angle), 0.0])


def right_angle_mark(p, angle, size=0.3, label_scale=0.55):
    """Elbow at p whose arms point along `angle` and `angle + 90 deg`."""
    d1, d2 = to_unit(angle), to_unit(angle + PI / 2)
    elbow = VMobject(color=MARK_COLOR, stroke_width=4).set_points_as_corners(
        [p + size * d1, p + size * (d1 + d2), p + size * d2]
    )
    dot = Dot(p, color=MARK_COLOR, radius=0.06)
    label = MathTex(r"90^\circ", color=MARK_COLOR).scale(label_scale)
    label.move_to(p + 2.4 * size * (d1 + d2) / np.sqrt(2))
    label.add_background_rectangle(color=BG_COLOR, opacity=0.85, buff=0.04)
    # z_index keeps the mark above the grid lines while the grid is animated
    return VGroup(elbow, dot, label).set_z_index(5)


def build(self):
    self.new_slide("Conformal Maps Preserve Angles")

    # ---- 1) the grid forms ---------------------------------------------------
    xs = np.arange(X_MIN, X_MAX + 1e-9, STEP)
    ys = np.arange(Y_MIN, Y_MAX + 1e-9, STEP)
    grid = make_grid(xs, ys, (X_MIN, X_MAX), (Y_MIN, Y_MAX))

    self.play(
        LaggedStart(*[Create(l) for l in grid[0]], lag_ratio=0.08),
        LaggedStart(*[Create(l) for l in grid[1]], lag_ratio=0.08),
        run_time=2.5,
    )
    mark = right_angle_mark(S(Z0), 0.0)
    self.play(FadeIn(mark, scale=1.5))

    # ---- 2) apply w = e^z --------------------------------------------------
    self.next_slide()
    map_label = MathTex(r"z \;\rightarrow\; w = e^{z}").scale(0.9)
    map_label.move_to(UP * 1.5).set_x(TEXT_X, direction=LEFT)
    rotation = np.angle(df(Z0))  # tangent directions turn by arg f'(z0)
    mark_after = right_angle_mark(F(Z0), rotation, size=0.2)  # cells are smaller here
    self.play(
        ApplyPointwiseFunction(lambda p: F(S_inv(p)), grid),
        Transform(mark, mark_after),
        FadeIn(map_label),
        run_time=3,
    )

    # ---- 3) zoom into the marked point ---------------------------------------
    self.next_slide()
    # The grid lines around Z0 (one cell either side), already mapped.
    half = 0.25
    patch = make_grid(
        [Z0.real - STEP, Z0.real, Z0.real + STEP],
        [Z0.imag - STEP, Z0.imag, Z0.imag + STEP],
        (Z0.real - half, Z0.real + half),
        (Z0.imag - half, Z0.imag + half),
        width=4,
    )
    patch.apply_function(lambda p: F(S_inv(p)))
    p0 = F(Z0)
    zoom_box = Square(side_length=1.0, color=WHITE, stroke_width=2).move_to(p0)
    self.play(Create(zoom_box))

    target = PIC_CENTER
    k = 4.5  # zoom factor
    self.add(patch)
    self.play(
        FadeOut(grid), FadeOut(mark), FadeOut(map_label),
        patch.animate.scale(k, about_point=p0).shift(target - p0),
        zoom_box.animate.scale(k, about_point=p0).shift(target - p0).set_opacity(0),
        run_time=2,
    )
    self.remove(zoom_box)
    zoom_mark = right_angle_mark(target, rotation, size=0.45, label_scale=0.7)
    zoom_note = Tex(r"Zoomed in: locally just a\\rotated, rescaled square grid",
                    tex_environment="flushleft", color=MUTED).scale(0.6)
    zoom_note.move_to(UP * 1.5).set_x(TEXT_X, direction=LEFT)
    self.play(FadeIn(zoom_mark, scale=1.5), FadeIn(zoom_note))

    # ---- 4) a second conformal map on the zoomed patch -------------------------
    self.next_slide()
    R = 2.5       # scene radius used to normalise local coordinates
    theta = 0.6   # extra rotation, so the right angle visibly turns

    def g(s):
        return np.exp(1j * theta) * (s + 0.25 * s ** 2)

    def G(p):
        s = complex(*(p - target)[:2]) / R
        w = R * g(s)
        return target + np.array([w.real, w.imag, 0.0])

    second_label = MathTex(r"w \;\rightarrow\; e^{i\theta}\left(w + a w^2\right)")
    second_label.scale(0.75).next_to(zoom_note, DOWN, buff=0.6, aligned_edge=LEFT)
    zoom_mark_after = right_angle_mark(target, rotation + theta, size=0.45, label_scale=0.7)
    self.play(
        ApplyPointwiseFunction(G, patch),
        Transform(zoom_mark, zoom_mark_after),
        FadeIn(second_label),
        run_time=3,
    )

    conclusion = Tex(r"Lengths change, \emph{angles} do not.", color=ACCENT).scale(0.75)
    conclusion.next_to(second_label, DOWN, buff=0.8, aligned_edge=LEFT)
    self.play(Write(conclusion))
