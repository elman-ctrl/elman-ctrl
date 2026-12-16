# Forma — Poster Studio

Design a geometric event poster in your browser. Open **index.html** directly, choose Orbit, Wave or Tiles, then adjust density, rotation, headline and caption. Export an opaque 1800 × 2400 PNG.

![Forma desktop preview](1440.png)

[Mobile layout](390.png)

## Implementation

Vanilla JavaScript draws paths and type on a fixed-resolution Canvas 2D surface. CSS scales the preview independently of the exported image. On narrow screens the poster stays visible while you adjust the controls. Five palettes, a randomizer and reset are included.

No build step, external requests or account required. Edits stay in memory until reload.

## Manual check

Switch compositions, change a palette, edit both fields and export. Confirm that the PNG matches the preview at 1800 × 2400. Reset restores the original Sonic Form poster.

## Automated checks

Install Python dependencies with `python -m pip install playwright pillow`, then run `python -m playwright install chromium` and `python test.py`. The script uses system Chromium when available. It checks all 15 design combinations at four viewport widths, keyboard rotation, reset, and the dimensions and background of the downloaded PNG.
