"""Slide 18: Example 4, the charged (Reissner-Nordstrom) black hole.

The equations are the Einstein-Maxwell system from the introduction of
Paper/Notes/RN_Penrose_Calculations.tex (units G = c = 4 pi eps_0 = 1), and the
RN metric is the boxed result of its derivation section.

Clicks:
  1) "The solution to", the Einstein-Maxwell equations, and the RN metric below them
  2) the metric moves to the top of the slide; the M term turns yellow and the
     Q term pink
  3) "The extra term gives rise to a new event horizon"
  4) the two terms are copied onto separate lines, with arrows to the horizons they
     produce: Q^2/r^2 -> r_- (inner), 2M/r -> r_+ (outer)
  5) everything but the metric fades out; an arrow, labelled with the
     transformation (tortoise -> Kruskal U_+-, V_+- -> arctan), points down to the
     metric in the compactified coordinates used for the Penrose diagram
  6) the transformed metric moves to the right; the Penrose diagram of the exterior
     region I alone (Fig. 2 of the RN notes, Q = 0.6M) is drawn on the left
  7) the key goes away; "What happens behind H^+?" appears
  8) "Extend by allowing all signs of U_+ and V_+"
  9) the text and the metric go away; region I shrinks and moves centre-right, to its
     place in the whole r_+ patch, and the rest of Fig. 3 appears: region III (mirror
     of I), the black hole II and white hole IV, and the inner horizon r = r_- (orange)
 10) top left: I and III are causally Schwarzschild; then the Birkhoff reminder
 11) bottom left: region IV
 12) top right: region II
 13) bottom right: "Where do they go?"
 14) a box in the centre of the diagram: "Maximal extension of the Reissner-Nordstrom"

The diagram uses the notes' relations (M = 1):
    U_+ V_+ = P_+(r) = (1 - r/r_+) e^{2 k_+ r} |r/r_- - 1|^{-k_+/k_-}
    r = const:  U~ = arctan(P_+(r) / tan V~),   t = const:  V_+ = -e^{2 k_+ t} U_+
    point = c + ((V~ - U~)/2, (V~ + U~)/2)       (c = bifurcation point)
"""

import numpy as np
from manim import *
from theme import *

from slide_content.s13_minkowski_infinities import (
    NULL_COLOR, SCR_TEMPLATE, SPATIAL_COLOR, TEMPORAL_COLOR, open_point,
)
from slide_content.s16_schwarzschild_kruskal import GRID_COLOR, HORIZON_COLOR, R_COLOR

EQ_SCALE = 0.9
M_COLOR = YELLOW
Q_COLOR = PINK
ARROW_GAP = 1.3      # space between the terms and r_+-, where the arrows go

# ---- Penrose diagrams of the r_+ patch (Figs. 2 and 3 of the notes) ----------------------
Q_EX = 0.6                                   # Q / M of the example
R_P, R_M = 1 + np.sqrt(1 - Q_EX ** 2), 1 - np.sqrt(1 - Q_EX ** 2)   # 1.8, 0.2
K_P, K_M = (R_P - R_M) / (2 * R_P ** 2), (R_P - R_M) / (2 * R_M ** 2)
R_CURVES = (1.15, 1.4, 1.8, 2.6)             # r / r_+ of the blue curves (I, III)
T_CURVES = (-3, -2, -1, 0, 1, 2, 3)          # 2 k_+ t of the grey lines
P_INSIDE = [np.tan(k * PI / 12) ** 2 for k in range(1, 6)]   # U_+ V_+ of r = const in II, IV
INNER_COLOR = "#e0864f"                      # r = r_- (orange, as in the notes)
R_IN_COLOR = GREY_B                          # r = const in II and IV

# Fig. 2 alone: region I big, on the left
D_CENTER = np.array([-6.1, -0.3, 0.0])      # scene point of the bifurcation point c
D_SCALE = 3.1                                # scene units per Penrose unit
# Fig. 3: the whole patch, centred (region I then sits centre-right)
F_CENTER = np.array([0.0, -0.4, 0.0])
F_SCALE = 1.75

_s = np.linspace(0, 1, 500)[1:-1]
V_FINE = PI / 2 * (3 * _s ** 2 - 2 * _s ** 3)   # V~ in (0, pi/2), dense near both ends


def P_plus(r):
    return (1 - r / R_P) * np.exp(2 * K_P * r) * np.abs(r / R_M - 1) ** (-K_P / K_M)


class Patch:
    """Maps (U~, V~) of the r_+ patch to the scene: c + scale ((V~-U~)/2, (V~+U~)/2)."""

    def __init__(self, center, scale):
        self.center, self.scale = center, scale

    def D(self, rt, tt):
        return self.center + self.scale * np.array([rt, tt, 0.0])

    def UV(self, u, v):
        return self.D((v - u) / 2, (v + u) / 2)

    def curve(self, u, v, start, end, color, width, flip_r=False, flip_t=False):
        """Polyline through (U~, V~) points, optionally mirrored in r~ and/or t~."""
        rt, tt = (v - u) / 2, (v + u) / 2
        rt, tt = (-rt if flip_r else rt), (-tt if flip_t else tt)
        c = VMobject(color=color, stroke_width=width)
        c.set_points_as_corners([start, *[self.D(a, b) for a, b in zip(rt, tt)], end])
        return c


def lbl(tex, color, at, direction, buff=0.12, scale=0.7):
    t = MathTex(tex, color=color, tex_template=SCR_TEMPLATE).scale(scale)
    t.set_stroke(BG_COLOR, width=5, background=True).set_z_index(5)
    return t.next_to(at, direction, buff=buff)


def region_label(name, at):
    t = Tex(rf"\textbf{{{name}}}").scale(0.7).move_to(at)
    return t.set_stroke(BG_COLOR, width=6, background=True)


def exterior_diagram(pt, full=False):
    """Region I (Fig. 2). With full=True, the labels are placed as in Fig. 3."""
    c, i0 = pt.UV(0, 0), pt.UV(-PI / 2, PI / 2)
    ip, im = pt.UV(0, PI / 2), pt.UV(-PI / 2, 0)
    fill = Polygon(c, im, i0, ip, stroke_width=0, fill_color=ACCENT, fill_opacity=0.1)
    horizons = VGroup(Line(c, ip), Line(c, im)).set_stroke(HORIZON_COLOR, 4).set_z_index(2)
    scri = VGroup(Line(im, i0), Line(i0, ip)).set_stroke(NULL_COLOR, 3.5).set_z_index(2)
    r_lines = VGroup(*[
        pt.curve(np.arctan(P_plus(k * R_P) / np.tan(V_FINE)), V_FINE, im, ip, R_COLOR, 3)
        for k in R_CURVES
    ])
    t_lines = VGroup(*[
        pt.curve(np.arctan(-np.tan(V_FINE) * np.exp(-k)), V_FINE, c, i0, GRID_COLOR, 1.5)
        for k in T_CURVES
    ])
    points = VGroup(open_point(i0, SPATIAL_COLOR), open_point(ip, TEMPORAL_COLOR),
                    open_point(im, TEMPORAL_COLOR)).set_z_index(4)
    labels = VGroup(
        lbl("i_0", SPATIAL_COLOR, i0, RIGHT),
        lbl("i_+", TEMPORAL_COLOR, ip, UR if full else UP, buff=0.08 if full else 0.12),
        lbl("i_-", TEMPORAL_COLOR, im, DR if full else DOWN, buff=0.08 if full else 0.12),
        lbl(r"\mathscr{I}^+", NULL_COLOR, pt.UV(-PI / 4, PI / 2), UR, buff=0.05),
        lbl(r"\mathscr{I}^-", NULL_COLOR, pt.UV(-PI / 2, PI / 4), DR, buff=0.05),
    )
    h_labels = VGroup(
        lbl(r"H^+\ (r = r_+)", HORIZON_COLOR, pt.UV(0, PI / 4), UL, buff=0.05, scale=0.6),
        lbl(r"H^-\ (r = r_+)", HORIZON_COLOR, pt.UV(-PI / 4, 0), DL, buff=0.05, scale=0.6),
    )
    region = region_label("I", pt.D(0.95, 0) if full else pt.D(0.3, 0.06))
    return VGroup(fill, horizons, scri, points, labels, r_lines, t_lines, region), h_labels


def rest_of_patch(pt):
    """Regions II, III, IV of the r_+ patch (Fig. 3), i.e. everything but region I."""
    c = pt.UV(0, 0)
    top, bottom = pt.UV(PI / 2, PI / 2), pt.UV(-PI / 2, -PI / 2)
    l_ip, l_im, l_i0 = pt.UV(PI / 2, 0), pt.UV(0, -PI / 2), pt.UV(PI / 2, -PI / 2)
    r_ip, r_im = pt.UV(0, PI / 2), pt.UV(-PI / 2, 0)

    # region III: mirror image of I (r~ -> -r~)
    fill3 = Polygon(c, l_im, l_i0, l_ip, stroke_width=0, fill_color=ACCENT, fill_opacity=0.1)
    horizons = VGroup(Line(c, l_ip), Line(c, l_im)).set_stroke(HORIZON_COLOR, 4).set_z_index(2)
    scri3 = VGroup(Line(l_im, l_i0), Line(l_i0, l_ip)).set_stroke(NULL_COLOR, 3.5).set_z_index(2)
    r3 = VGroup(*[
        pt.curve(np.arctan(P_plus(k * R_P) / np.tan(V_FINE)), V_FINE, l_im, l_ip, R_COLOR, 3,
                 flip_r=True)
        for k in R_CURVES
    ])
    t3 = VGroup(*[
        pt.curve(np.arctan(-np.tan(V_FINE) * np.exp(-k)), V_FINE, c, l_i0, GRID_COLOR, 1.5,
                 flip_r=True)
        for k in T_CURVES
    ])
    # regions II (U~, V~ > 0) and IV (its mirror t~ -> -t~)
    fill24 = VGroup(Polygon(c, r_ip, top, l_ip), Polygon(c, r_im, bottom, l_im))\
        .set_stroke(width=0).set_fill(GREY_E, 0.35)
    r24, t24 = VGroup(), VGroup()
    for flip in (False, True):
        a, b = (l_im, r_im) if flip else (l_ip, r_ip)
        for p in P_INSIDE:
            r24.add(pt.curve(np.arctan(p / np.tan(V_FINE)), V_FINE, a, b, R_IN_COLOR, 1.8,
                             flip_t=flip))
        for k in T_CURVES:
            t24.add(pt.curve(np.arctan(np.tan(V_FINE) * np.exp(-k)), V_FINE, c,
                             bottom if flip else top, GRID_COLOR, 1.5, flip_t=flip))
    inner = VGroup(Line(l_ip, top), Line(top, r_ip),
                   Line(l_im, bottom), Line(bottom, r_im)).set_stroke(INNER_COLOR, 4).set_z_index(2)

    points = VGroup(open_point(l_i0, SPATIAL_COLOR), open_point(l_ip, TEMPORAL_COLOR),
                    open_point(l_im, TEMPORAL_COLOR)).set_z_index(4)
    labels = VGroup(
        lbl("i_0", SPATIAL_COLOR, l_i0, LEFT),
        lbl("i_+", TEMPORAL_COLOR, l_ip, UL, buff=0.08),
        lbl("i_-", TEMPORAL_COLOR, l_im, DL, buff=0.08),
        lbl(r"\mathscr{I}^+", NULL_COLOR, pt.UV(PI / 2, -PI / 4), UL, buff=0.05),
        lbl(r"\mathscr{I}^-", NULL_COLOR, pt.UV(PI / 4, -PI / 2), DL, buff=0.05),
        lbl("r = r_+", HORIZON_COLOR, pt.UV(0, 0.45), DR, buff=0.08, scale=0.6),
        lbl("r = r_-", INNER_COLOR, pt.UV(PI / 4, PI / 2), UR, buff=0.05, scale=0.6),
        lbl("r = r_-", INNER_COLOR, pt.UV(-PI / 2, -PI / 4), DR, buff=0.05, scale=0.6),
    )
    regions = VGroup(region_label("II", pt.D(0, 0.5)), region_label("III", pt.D(-0.95, 0)),
                     region_label("IV", pt.D(0, -0.5)))
    return VGroup(fill3, fill24, t3, t24, r3, r24, horizons, scri3, inner,
                  points, labels, regions)


def build(self):
    self.new_slide("Charged Black Hole")
    rule = self.chrome[1]

    # ---- 1) the Einstein-Maxwell system and its solution -----------------------------
    intro = Tex("The solution to").scale(0.8)
    eqs = MathTex(
        r"G_{\mu\nu} = 8\pi\, T^{\rm EM}_{\mu\nu},",
        r"\qquad \nabla_\mu F^{\mu\nu} = 0,",
        r"\qquad \nabla_{[\mu} F_{\nu\rho]} = 0",
    ).scale(EQ_SCALE)
    metric = MathTex(
        r"ds^2 = -f(r)\,dt^2 + \frac{dr^2}{f(r)} + r^2\,d\Omega^2,",
        r"\qquad f(r) = 1 -",
        r"\frac{2M}{r}",
        r"+",
        r"\frac{Q^2}{r^2}",
    ).scale(EQ_SCALE)
    m_term, q_term = metric[2], metric[4]

    group = VGroup(intro, eqs).arrange(DOWN, buff=0.6)
    group.next_to(rule, DOWN, buff=0.8)
    eqs.set_x(0)
    intro.align_to(eqs, LEFT)
    metric.next_to(eqs, DOWN, buff=0.9).set_x(0)

    self.play(FadeIn(intro, shift=RIGHT * 0.3))
    self.play(Write(eqs), run_time=2)
    self.play(Write(metric), run_time=2)

    # ---- 2) the metric moves to the top; M and Q terms coloured ----------------------
    self.next_slide()
    self.play(FadeOut(intro), FadeOut(eqs),
              metric.animate.next_to(rule, DOWN, buff=0.5).set_x(0), run_time=1.2)
    self.play(m_term.animate.set_color(M_COLOR), q_term.animate.set_color(Q_COLOR))

    # ---- 3) the extra term gives a new horizon ----------------------------------------
    self.next_slide()
    sentence = Tex("The extra term gives rise to a new event horizon").scale(0.8)
    sentence.next_to(metric, DOWN, buff=0.7).set_x(0)
    self.play(FadeIn(sentence, shift=UP * 0.2))

    # ---- 4) each term on its own line, arrows to the horizon it produces -----------------
    # Q term -> inner horizon r_-, M term -> outer horizon r_+
    self.next_slide()
    q_line = MathTex(r"\frac{Q^2}{r^2}", color=Q_COLOR).scale(EQ_SCALE)
    m_line = MathTex(r"\frac{2M}{r}", color=M_COLOR).scale(EQ_SCALE)
    terms = VGroup(q_line, m_line).arrange(DOWN, buff=0.7)
    terms.next_to(sentence, DOWN, buff=0.7)

    def target(sym, sign, name, color):
        formula = MathTex(sym, rf"= M {sign} \sqrt{{M^2 - Q^2}}").scale(EQ_SCALE)
        formula[0].set_color(color)
        return VGroup(formula, Tex(f"({name} horizon)", color=MUTED).scale(0.65)
                      ).arrange(RIGHT, buff=0.4)

    r_minus = target("r_-", "-", "inner", Q_COLOR)
    r_plus = target("r_+", "+", "outer", M_COLOR)
    targets = VGroup(r_minus, r_plus)
    targets.next_to(terms, RIGHT, buff=ARROW_GAP)
    for term, tgt in ((q_line, r_minus), (m_line, r_plus)):
        tgt.set_y(term.get_y())
    VGroup(terms, targets).set_x(0)        # centre the block on the slide
    start_x = terms.get_right()[0]           # both arrows start here: same length
    arrows = VGroup(*[
        Arrow([start_x, term.get_y(), 0], tgt[0].get_left(), buff=0.2,
              color=term.get_color(), stroke_width=5, max_tip_length_to_length_ratio=0.3)
        for term, tgt in ((q_line, r_minus), (m_line, r_plus))
    ])

    self.play(TransformFromCopy(q_term, q_line), TransformFromCopy(m_term, m_line),
              run_time=1.2)
    self.play(GrowArrow(arrows[0]), GrowArrow(arrows[1]))
    self.play(FadeIn(r_minus, shift=RIGHT * 0.2), FadeIn(r_plus, shift=RIGHT * 0.2))

    # ---- 5) only the metric stays; the transformation to the diagram's coordinates ------
    # Kruskal coordinates for each horizon, then compactified as for Minkowski
    # (RN notes, "Kruskal coordinates for each horizon" and "Building the Penrose diagram")
    self.next_slide()
    self.play(FadeOut(VGroup(sentence, terms, arrows, targets)))

    arrow = Arrow(UP * 0.7, DOWN * 0.7, buff=0, color=ACCENT, stroke_width=5)
    arrow.next_to(metric, DOWN, buff=0.25).set_x(0)
    how = VGroup(
        MathTex(r"r_* = \int \frac{dr}{f},\quad u = t - r_*,\quad v = t + r_*"),
        MathTex(r"U_\pm = -e^{\mp\kappa_\pm u},\quad V_\pm = \pm\, e^{\pm\kappa_\pm v}"),
        MathTex(r"\tan\tilde{U} = U_\pm,\quad \tan\tilde{V} = V_\pm"),
    ).set_color(MUTED).scale(0.55).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    how.next_to(arrow, RIGHT, buff=0.35)
    transformed = MathTex(
        r"ds^2 = \frac{f}{\kappa_\pm^2\, P_\pm(r)}\,"
        r"\frac{d\tilde{U}\, d\tilde{V}}{\cos^2\tilde{U}\,\cos^2\tilde{V}} + r^2\, d\Omega^2"
    ).scale(EQ_SCALE)
    transformed.next_to(arrow, DOWN, buff=0.25).set_x(0)
    p_rel = MathTex(r"U_\pm V_\pm = P_\pm(r),\qquad "
                    r"\kappa_\pm = \tfrac12 \left|f'(r_\pm)\right|", color=MUTED)\
        .scale(EQ_SCALE * 0.7)
    p_rel.next_to(transformed, DOWN, buff=0.25).set_x(0)

    self.play(GrowArrow(arrow), FadeIn(how, shift=RIGHT * 0.2))
    self.play(Write(transformed), FadeIn(p_rel), run_time=1.8)

    # ---- 6) Penrose diagram of the exterior region I (Fig. 2 of the notes) --------------
    self.next_slide()
    col_x = 3.6                                  # centre of the text column on the right
    eq_block = VGroup(transformed.copy(), p_rel.copy()).scale(0.8)
    eq_block.arrange(DOWN, buff=0.2).next_to(rule, DOWN, buff=0.45).set_x(col_x)
    self.play(FadeOut(VGroup(metric, arrow, how)),
              transformed.animate.move_to(eq_block[0]).scale(0.8),
              p_rel.animate.move_to(eq_block[1]).scale(0.8), run_time=1.2)

    ext, h_labels = exterior_diagram(Patch(D_CENTER, D_SCALE))
    fill, horizons, scri, points, labels, r_lines, t_lines, region = ext

    def key_row(swatch, text):
        return VGroup(swatch, Tex(text, tex_template=SCR_TEMPLATE).scale(0.55))\
            .arrange(RIGHT, buff=0.3)

    def swatch(color, width):
        return Line(ORIGIN, RIGHT * 0.55, color=color, stroke_width=width)

    key = VGroup(
        key_row(swatch(R_COLOR, 3), r"$r = $ const ($r/r_+ = 1.15,\ 1.4,\ 1.8,\ 2.6$)"),
        key_row(swatch(GRID_COLOR, 2), r"$t = $ const ($2\kappa_+ t = 0, \pm1, \pm2, \pm3$)"),
        key_row(swatch(HORIZON_COLOR, 4), r"horizons $H^\pm$ at $r = r_+$"),
        key_row(swatch(NULL_COLOR, 3.5), r"null infinity $\mathscr{I}^\pm$"),
    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    example = Tex(r"Region I only, $Q = 0.6\,M$", color=MUTED).scale(0.55)
    VGroup(key, example).arrange(DOWN, buff=0.4, aligned_edge=LEFT)\
        .next_to(eq_block, DOWN, buff=0.8).set_x(col_x)

    self.play(FadeIn(fill), Create(horizons), Create(scri), run_time=1.5)
    self.play(FadeIn(points), FadeIn(labels), FadeIn(h_labels))
    self.play(Create(r_lines, lag_ratio=0.2), Create(t_lines, lag_ratio=0.1),
              FadeIn(region), FadeIn(key, shift=UP * 0.15), FadeIn(example), run_time=2.5)

    # ---- 7) the key goes away; "What happens behind H^+?" -------------------------------
    self.next_slide()
    question = Tex(r"What happens behind $H^+$?").scale(0.8)
    extend = Tex(r"Extend by allowing all signs of $U_+$ and $V_+$", color=MUTED).scale(0.6)
    VGroup(question, extend).arrange(DOWN, buff=0.35)\
        .next_to(eq_block, DOWN, buff=1.0).set_x(col_x)
    self.play(FadeOut(key), FadeOut(example))
    self.play(FadeIn(question, shift=UP * 0.15))

    # ---- 8) how: all signs of U_+, V_+ ----------------------------------------------------
    self.next_slide()
    self.play(FadeIn(extend, shift=UP * 0.15))

    # ---- 9) region I moves centre-right; the rest of the r_+ patch (Fig. 3) appears -------
    self.next_slide()
    full = Patch(F_CENTER, F_SCALE)
    ext_new, _ = exterior_diagram(full, full=True)
    rest = rest_of_patch(full)
    fill3, fill24, t3, t24, r3, r24, horizons2, scri3, inner, points3, labels3, regions3 = rest
    self.play(FadeOut(VGroup(question, extend, transformed, p_rel, h_labels)), run_time=0.8)
    self.play(Transform(ext, ext_new), run_time=1.5)
    self.play(FadeIn(fill3), FadeIn(fill24), Create(horizons2), Create(scri3), run_time=1.2)
    self.play(Create(inner), run_time=1.2)
    self.play(Create(r3, lag_ratio=0.2), Create(t3, lag_ratio=0.1),
              Create(r24, lag_ratio=0.1), Create(t24, lag_ratio=0.1), run_time=2.5)
    self.play(FadeIn(points3), FadeIn(labels3), FadeIn(regions3))

    # ---- 10-13) remarks in the four corners, around the diagram --------------------------
    def corner_text(*lines, color=TEXT_COLOR, scale=0.55):
        return Tex(r"\\".join(lines), tex_environment="flushleft", color=color).scale(scale)

    top_y = rule.get_bottom()[1] - 0.35
    side_buff = 0.5
    bottom_buff = 0.8                                   # keeps clear of the footer

    # 10) top left: I and III are Schwarzschild-like
    self.next_slide()
    tl = corner_text("Regions I and III are", "causally identical", "to Schwarzschild.")
    tl.to_edge(LEFT, buff=side_buff).set_y(top_y, direction=UP)
    birkhoff = corner_text("After all, remember", r"Birkhoff's theorem.", color=MUTED)
    birkhoff.next_to(tl, DOWN, buff=0.3, aligned_edge=LEFT)
    self.play(FadeIn(tl, shift=RIGHT * 0.2))
    self.play(FadeIn(birkhoff, shift=RIGHT * 0.2))

    # 11) bottom left: IV
    self.next_slide()
    bl = corner_text("In region IV, all observers", "are destined to escape", "into I or III.")
    bl.to_edge(LEFT, buff=side_buff).to_edge(DOWN, buff=bottom_buff)
    self.play(FadeIn(bl, shift=RIGHT * 0.2))

    # 12) top right: II
    self.next_slide()
    tr = corner_text("In region II, all observers", "are destined to reach", r"the inner horizon\ldots")
    tr.to_edge(RIGHT, buff=side_buff).set_y(top_y, direction=UP)
    self.play(FadeIn(tr, shift=LEFT * 0.2))

    # 13) bottom right
    self.next_slide()
    br = corner_text("Where do they go?", scale=0.65)
    br.to_edge(RIGHT, buff=side_buff).to_edge(DOWN, buff=bottom_buff)
    self.play(FadeIn(br, shift=LEFT * 0.2))

    # ---- 14) box in the centre of the diagram ---------------------------------------------
    self.next_slide()
    box_text = Tex(r"Maximal extension of the\\Reissner--Nordstr\"om").scale(0.7)
    box = SurroundingRectangle(box_text, buff=0.3, color=ACCENT, stroke_width=4,
                               corner_radius=0.15).set_fill(BG_COLOR, 1)
    VGroup(box, box_text).move_to(F_CENTER).set_z_index(10)
    box_text.set_z_index(11)
    self.play(FadeIn(box, scale=0.9), FadeIn(box_text, scale=0.9))
