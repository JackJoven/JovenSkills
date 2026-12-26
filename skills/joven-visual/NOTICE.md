# Third-Party Attribution & License Notice (`joven-visual`)

This skill adapts design systems and visual workflows from the following MIT-licensed open-source skills:

- **`JimLiu/baoyu-skills`** (MIT License, Copyright (c) 2026 Jim Liu)
  - Source: https://github.com/JimLiu/baoyu-skills
  - Adapted components (strictly excluding `baoyu-danger-*` web-scraper skills):
    - `baoyu-xhs-images` → `references/xhs-cards.md` (3 outline strategies, 12 styles × 8 layouts × 3 palettes matrix, image-1 `--ref` anchor chain).
    - `baoyu-comic` → `references/knowledge-comic.md` (`characters.png` reference lock, art/tone/layout dimensions, storyboard-first workflow).
    - `baoyu-infographic` → `references/infographic-matrix.md` (21 layouts × 22 styles matrix, verbatim data fidelity, credential redaction).
    - `baoyu-diagram` → `references/svg-diagram.md`, `themes/{dark,light}.json`, and Python stdlib re-implementation `scripts/svg_theme_switch.py` (CSS custom property theming, 8-layer opaque `--mask` ordering, offline SVG standards).

Clean-room original component:
- The **Swiss International Grid HTML→PNG** specification inside `references/xhs-cards.md` is written 100% clean-room from classical Swiss typographic grid principles. No AGPL-licensed code or prompts are included.

---

## MIT License Text (Applies to Adapted Components)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
