"""PowerPoint-style presentation built with manim + manim-slides.

Render the slides (1080p60 by default; add -ql for a fast 480p draft):
    manim-slides render presentation.py Presentation
    manim-slides render -ql presentation.py Presentation

Present (fullscreen, arrow keys / space to advance, Q to quit):
    manim-slides present Presentation

Export to a standalone HTML file (open in any browser):
    manim-slides convert Presentation presentation.html
    manim-slides convert --to pptx Presentation presentation.pptx   # PowerPoint

Where to edit
-------------
    theme.py                 colours, talk title/author/venue/date, resolution
    slide_content/sNN_*.py   one file per slide; each has a build(self) function
    presentation.py          (this file) shared helpers

Slides play in the order of the number in their file name (s01_, s02_, ...).
To reorder, rename the files. To add a slide, copy a slide_content file, give
it a new name/number and edit its build() function. Nothing else to change.
Inside a slide, `self.next_slide()` pauses until you press "next" (a click),
and `self.new_slide(title)` clears the previous slide and draws header/footer.
"""

import importlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *
from manim.animation.animation import prepare_animation
from manim_slides import Slide

from theme import *

# ------------------------------------------------------- slide order ------
# Every file named s<number>_<anything>.py in slide_content/ is a slide.
# They play in order of that number, so to reorder slides just rename files.
SLIDE_DIR = Path(__file__).resolve().parent / "slide_content"


def _slide_number(path):
    return int(re.match(r"s(\d+)_", path.name).group(1))


def load_slides():
    files = sorted(
        (f for f in SLIDE_DIR.glob("s*_*.py") if re.match(r"s\d+_", f.name)),
        key=_slide_number,
    )
    numbers = [_slide_number(f) for f in files]
    dupes = sorted({n for n in numbers if numbers.count(n) > 1})
    if dupes:
        names = [f.name for f in files if _slide_number(f) in dupes]
        raise RuntimeError(f"Two slide files share a number: {names}")
    return [importlib.import_module(f"slide_content.{f.stem}") for f in files]


SLIDES = load_slides()


class Presentation(Slide):
    # ------------------------------------------------- shared helpers -----
    def setup(self):
        super().setup()
        self.slide_number = 0
        self.chrome = VGroup()  # header + footer of the current slide
        # Animation speed: 1.0 = normal, 0.9 = 10% slower. A slide can change it
        # for itself (set it at the start of build(), reset it to 1.0 at the end).
        self.play_speed = 1.0

    def play(self, *animations, **kwargs):
        """Scene.play, with every run time divided by self.play_speed."""
        if self.play_speed != 1.0:
            animations = [prepare_animation(a) for a in animations]
            run_time = kwargs.get("run_time", max(a.run_time for a in animations))
            kwargs["run_time"] = run_time / self.play_speed
        super().play(*animations, **kwargs)

    def bullet_list(self, *items, scale=1.0):
        """Left-aligned bullet list, placed under the title bar."""
        bl = BulletedList(*items, buff=0.35).scale(scale)
        return bl.to_edge(LEFT, buff=0.9).shift(UP * 0.3)

    def make_chrome(self, title):
        header = Tex(rf"\textbf{{{title}}}").scale(0.9)
        header.to_corner(UL, buff=0.5)
        rule = Line(LEFT, RIGHT, color=ACCENT, stroke_width=3)
        rule.set_width(config.frame_width - 1).next_to(header, DOWN, buff=0.2)
        rule.align_to(header, LEFT)

        footer_l = Tex(rf"{AUTHOR} \quad|\quad {TALK_TITLE}", color=MUTED).scale(0.4)
        footer_l.to_corner(DL, buff=0.3)
        footer_r = Tex(str(self.slide_number), color=MUTED).scale(0.45)
        footer_r.to_corner(DR, buff=0.3)
        return VGroup(header, rule, footer_l, footer_r)

    def new_slide(self, title=None):
        """Pause, clear everything on screen, and draw the new slide's frame.

        Returns the header/footer group so slides can position content below it.
        """
        self.slide_number += 1
        if self.mobjects:
            self.next_slide()
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        if title is not None:
            self.chrome = self.make_chrome(title)
            self.play(FadeIn(self.chrome, shift=0.2 * DOWN), run_time=0.5)
        return self.chrome

    # ---------------------------------------------------------- build -----
    def construct(self):
        for slide in SLIDES:
            slide.build(self)
