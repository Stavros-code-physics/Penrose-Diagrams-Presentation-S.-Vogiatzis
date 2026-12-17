"""Look of the whole talk: colours, talk info, resolution, default text colour.

Edit this file to change things that appear on every slide.
"""

from manim import *

# Colours
BG_COLOR = "#0f1117"
ACCENT = "#4fa3e0"
TEXT_COLOR = WHITE
MUTED = GREY_B

# Talk info (title slide + footer)
TALK_TITLE = "Penrose Diagrams"
AUTHOR = "S. Vogiatzis"
VENUE = "GR and Gravity — University of Crete"
DATE = "2026"

config.background_color = BG_COLOR
# 1080p60 output by default. Only applied when no lower/higher quality flag
# (-ql, -qm, -qk) was given, so quick draft renders stay fast.
if config.quality not in ("low_quality", "medium_quality", "fourk_quality"):
    config.pixel_width = 1920
    config.pixel_height = 1080
    config.frame_rate = 60

Tex.set_default(color=TEXT_COLOR)
MathTex.set_default(color=TEXT_COLOR)
Text.set_default(color=TEXT_COLOR)
