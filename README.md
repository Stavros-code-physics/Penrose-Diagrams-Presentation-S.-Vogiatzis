# Penrose Diagrams — Presentation

A slide presentation built with [manim](https://www.manim.community/) and
[manim-slides](https://manim-slides.eertmans.be/).

The presentation can also be viewed by clicking the .html file. It will open in a new browser window.

Run all commands from this folder.

## Render

```bash
# Final quality: 1920x1080, 60 fps (the default set in theme.py)
manim-slides render presentation.py Presentation

# Fast draft while editing: 854x480, 15 fps
manim-slides render -ql presentation.py Presentation

# Other qualities
manim-slides render -qm presentation.py Presentation   # 1280x720, 30 fps
manim-slides render -qk presentation.py Presentation   # 3840x2160, 60 fps (slow)
```

Each render replaces the previous one in `slides/`. The commands below use
whatever was rendered last, so render at final quality before presenting or
exporting.

## Present

```bash
manim-slides present Presentation
```

Space or right arrow goes to the next step, left arrow goes back, and Q quits.

## Export

```bash
# Standalone HTML page, opens in any browser
manim-slides convert Presentation presentation.html

# PowerPoint file
manim-slides convert --to pptx Presentation presentation.pptx

# PDF (one still image per step, no animation)
manim-slides convert --to pdf Presentation presentation.pdf
```

## Where to edit

| File | What it controls |
|---|---|
| `theme.py` | Colours, talk title, author, venue, date, resolution |
| `slide_content/sNN_*.py` | One file per slide; edit its `build(self)` function |
| `presentation.py` | Shared helpers (header, footer, bullet lists) |

Slides play in the order of the number in their file name (`s01_`, `s02_`, ...).

- **Reorder slides:** rename the files. Two files must not share a number.
- **Add a slide:** copy a file in `slide_content/`, give it a new number and
  name, and edit its `build(self)` function. Nothing else needs changing.
- **Remove a slide:** delete its file (or move it out of `slide_content/`).
  Gaps in the numbering are fine.
