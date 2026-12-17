"""Slide 13: Example 1 continued, adding the points at infinity.

Continues directly from slide 12 (uses the objects stored in `self.minkowski`),
so it must come right after it.

Clicks:
  1) the equations of slide 12 fade; the mapped grid becomes a smooth triangle,
     then the U~ and V~ axes are drawn
  2) "Let's add the points at infinity"
  3) the conformal factor Lambda = 2 cos U~ cos V~ of this compactification
     (d~s^2 = Lambda^2 ds^2, slide 9) and where it vanishes (slide 10)
  4) spatial infinity i_0: equations, then the point on the diagram
  5) temporal infinities i_+, i_-: equations, then the points
  6) past null infinity scri^-: equations, then the lower-right edge
  7) future null infinity scri^+: equations, then the upper-right edge

The triangle is drawn in r~ = (V~ - U~)/2 (right), t~ = (V~ + U~)/2 (up):
i_0 is at (pi/2, 0), i_+- at (0, +-pi/2).

Animations on this slide run at PLAY_SPEED (0.9 = 10% slower than normal).
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s11_minkowski_example import U_COLOR, V_COLOR
from slide_content.s12_minkowski_compactified import PENROSE_ORIGIN, PENROSE_SCALE

PLAY_SPEED = 0.9         # 10% slower than the rest of the talk

FILL_COLOR = ACCENT
SPATIAL_COLOR = RED_C     # same colours as the causal-structure slide:
TEMPORAL_COLOR = BLUE_C   # spacelike, timelike, null
NULL_COLOR = YELLOW

# \mathscr (for scri) needs mathrsfs, which manim's default template lacks
SCR_TEMPLATE = TexTemplate()
SCR_TEMPLATE.add_to_preamble(r"\usepackage{mathrsfs}")

TEXT_LEFT = -2.0          # left edge of the text on the right
EQ_SCALE = 0.48
ROW_GAP = 0.22


def P(rt, tt):
    """(r~, t~) -> scene point."""
    return PENROSE_ORIGIN + PENROSE_SCALE * np.array([rt, tt, 0.0])


I_PLUS, I_MINUS, I_ZERO = P(0, PI / 2), P(0, -PI / 2), P(PI / 2, 0)
AXIS_OVERHANG = 0.45     # how far the U~, V~ axes reach past the triangle (r~, t~ units)


def brace_block(rows, left=False, right=True, align="rcl"):
    """Rows of an array with a brace on the left and/or right."""
    body = r"\\".join(rows)
    l = r"\left\{" if left else r"\left."
    r = r"\right\}" if right else r"\right."
    return rf"{l}\begin{{array}}{{{align}}} {body} \end{{array}}{r}"


IFF = r"\Leftrightarrow"

# (U~ V~ block, u v block, r t block, label lines, colour)
ROWS = [
    ([r"\tilde{U} &=& -\pi/2", r"\tilde{V} &=& \pi/2"],
     [r"u &\to& -\infty", r"v &\to& \infty"],
     [r"r \to \infty", r"t \text{ finite}"],
     [r"spatial $\infty$, $i_0$"], SPATIAL_COLOR),
    ([r"\tilde{U} &=& \pm\pi/2", r"\tilde{V} &=& \pm\pi/2"],
     [r"u &\to& \pm\infty", r"v &\to& \pm\infty"],
     [r"t \to \pm\infty", r"r \text{ finite}"],
     [r"past and future", r"temporal $\infty$, $i_\pm$"], TEMPORAL_COLOR),
    ([r"\tilde{U} &=& -\pi/2", r"|\tilde{V}| &\neq& \pi/2"],
     [r"u \to -\infty", r"v \text{ finite}"],
     [r"r \to \infty", r"t \to -\infty", r"r + t \text{ finite}"],
     [r"past null $\infty$", r"$\mathscr{I}^-$"], NULL_COLOR),
    ([r"|\tilde{U}| &\neq& \pi/2", r"\tilde{V} &=& \pi/2"],
     [r"u \text{ finite}", r"v \to \infty"],
     [r"r \to \infty", r"t \to \infty", r"r - t \text{ finite}"],
     [r"future null $\infty$", r"$\mathscr{I}^+$"], NULL_COLOR),
]


def make_rows():
    """One VGroup per row: [UV block, <=>, uv block, <=>, rt block, label]."""
    rows = VGroup()
    for uv_tilde, uv, rt, label, color in ROWS:
        uv_align = "rcl" if "&" in uv[0] else "c"
        parts = VGroup(
            MathTex(brace_block(uv_tilde)),
            MathTex(IFF),
            MathTex(brace_block(uv, left=True, align=uv_align)),
            MathTex(IFF),
            MathTex(brace_block(rt, left=True, align="c")),
            VGroup(*[Tex(line, color=color, tex_template=SCR_TEMPLATE) for line in label])
            .arrange(DOWN, buff=0.08, aligned_edge=LEFT),
        ).scale(EQ_SCALE)
        rows.add(parts)
    # line the columns up across rows: each column as wide as its widest entry
    widths = [max(r[i].width for r in rows) for i in range(6)]
    x = TEXT_LEFT
    for i, w in enumerate(widths):
        for r in rows:
            if i == 5:
                r[i].set_x(x, direction=LEFT)      # labels: left aligned
            else:
                r[i].set_x(x + w / 2)               # the rest: centred
        x += w + 0.18
    return rows


def open_point(p, color):
    """Hollow circle: the points at infinity are not part of spacetime."""
    return Circle(radius=0.09, color=color, stroke_width=4).set_fill(BG_COLOR, 1).move_to(p)


def build(self):
    m = self.minkowski
    header, rule, footer_l, footer_r = self.chrome
    self.play_speed = PLAY_SPEED

    # ---- 1) the grid becomes a smooth triangle ----------------------------------------
    self.next_slide()
    self.slide_number += 1
    new_number = Tex(str(self.slide_number), color=MUTED).scale(0.45).to_corner(DR, buff=0.3)

    fill = Polygon(I_MINUS, I_ZERO, I_PLUS, stroke_width=0,
                   fill_color=FILL_COLOR, fill_opacity=0.18)
    r0_edge = Line(I_MINUS, I_PLUS, color=GREY_A, stroke_width=3)
    scri_minus = Line(I_MINUS, I_ZERO, color=GREY_B, stroke_width=2.5)
    scri_plus = Line(I_ZERO, I_PLUS, color=GREY_B, stroke_width=2.5)
    r0_lbl = MathTex("r = 0", color=MUTED).scale(0.55)
    r0_lbl.next_to(r0_edge, LEFT, buff=0.15).shift(DOWN * 1.3)  # below the axes

    self.play(
        FadeOut(m["equations"]), FadeOut(m["t0_lbl"]),
        FadeOut(m["grid"]), FadeOut(m["r_axis"]),
        ReplacementTransform(m["t_axis"], r0_edge),
        ReplacementTransform(m["r0_lbl"], r0_lbl),
        FadeIn(fill), Create(scri_minus), Create(scri_plus),
        Transform(footer_r, new_number),
        run_time=2,
    )

    # The U~ and V~ axes: the light rays through r~ = t~ = 0, i.e. V~ = 0 and U~ = 0.
    # U~ grows up-left, V~ grows up-right. Each passes through the origin on the
    # r = 0 edge and reaches a little past the triangle on both sides.
    a = AXIS_OVERHANG
    u_axis = Arrow(P(PI / 4, -PI / 4), P(-a, a), buff=0, color=U_COLOR,   # along V~ = 0
                   stroke_width=3, max_tip_length_to_length_ratio=0.08)
    v_axis = Arrow(P(-a, -a), P(PI / 4 + a, PI / 4 + a), buff=0, color=V_COLOR,  # U~ = 0
                   stroke_width=3, max_tip_length_to_length_ratio=0.08)
    u_lbl = MathTex(r"\tilde{U}", color=U_COLOR).scale(0.7).next_to(u_axis.get_end(), UL, buff=0.05)
    v_lbl = MathTex(r"\tilde{V}", color=V_COLOR).scale(0.7).next_to(v_axis.get_end(), UR, buff=0.05)
    self.play(GrowArrow(u_axis), GrowArrow(v_axis), run_time=1.2)
    self.play(FadeIn(u_lbl), FadeIn(v_lbl))

    # ---- 2) heading ---------------------------------------------------------------------
    self.next_slide()
    heading = Tex("Let's add the points at infinity").scale(0.8)
    heading.next_to(rule, DOWN, buff=0.4).set_x(TEXT_LEFT, direction=LEFT)
    self.play(FadeIn(heading, shift=UP * 0.2))

    # ---- 3) the conformal factor Lambda of this compactification ----------------------
    self.next_slide()
    lam = MathTex(
        r"\Lambda = 2\cos\tilde{U}\cos\tilde{V}:", r"\quad",
        r"d\tilde{s}^2 = \Lambda^2 ds^2 = -4\, d\tilde{U}\, d\tilde{V}"
        r" + \sin^2\!\left(\tilde{V} - \tilde{U}\right) d\Omega^2",
    ).scale(0.58)
    lam_zero = MathTex(
        r"\Lambda = 0", r"\;\Leftrightarrow\;",
        r"\tilde{U} = \pm\pi/2 \ \text{ or } \ \tilde{V} = \pm\pi/2",
    ).scale(0.58)
    lam_zero[0].set_color(ACCENT)
    lam_block = VGroup(lam, lam_zero).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    lam_block.next_to(heading, DOWN, buff=0.3).set_x(TEXT_LEFT, direction=LEFT)
    self.play(Write(lam), run_time=1.8)
    self.play(FadeIn(lam_zero, shift=UP * 0.15))

    rows = make_rows()
    y = lam_block.get_bottom()[1] - 0.35
    for r in rows:
        r.set_y(y - r.height / 2)
        y -= r.height + ROW_GAP

    # ---- 4-7) each set of equations, then its points on the diagram ---------------------
    def lbl(tex, color, at, direction, buff=0.15):
        return MathTex(tex, color=color, tex_template=SCR_TEMPLATE).scale(0.75)\
            .next_to(at, direction, buff=buff)

    drawings = [
        # i_0
        lambda: [VGroup(open_point(I_ZERO, SPATIAL_COLOR),
                        lbl("i_0", SPATIAL_COLOR, I_ZERO, RIGHT))],
        # i_+ and i_-
        lambda: [VGroup(open_point(I_PLUS, TEMPORAL_COLOR),
                        lbl("i_+", TEMPORAL_COLOR, I_PLUS, UP)),
                 VGroup(open_point(I_MINUS, TEMPORAL_COLOR),
                        lbl("i_-", TEMPORAL_COLOR, I_MINUS, DOWN))],
        # scri^-: the lower-right edge
        lambda: [VGroup(scri_minus.copy().set_stroke(NULL_COLOR, 5),
                        lbl(r"\mathscr{I}^-", NULL_COLOR, scri_minus.point_from_proportion(0.3),
                            DR, buff=0.1))],
        # scri^+: the upper-right edge
        lambda: [VGroup(scri_plus.copy().set_stroke(NULL_COLOR, 5),
                        lbl(r"\mathscr{I}^+", NULL_COLOR, scri_plus.point_from_proportion(0.7),
                            UR, buff=0.1))],
    ]
    points = VGroup()  # drawn on top of the null edges
    for row, draw in zip(rows, drawings):
        self.next_slide()
        self.play(LaggedStart(*[FadeIn(part, shift=UP * 0.15) for part in row],
                              lag_ratio=0.25), run_time=1.5)
        for item in draw():
            mark, text = item
            if isinstance(mark, Line):
                self.play(Create(mark), FadeIn(text), run_time=1.2)
                self.bring_to_front(points)
            else:
                self.play(GrowFromCenter(mark), FadeIn(text), run_time=0.8)
                points.add(mark)

    self.play_speed = 1.0
