# Vendored course kit

Copied from `course-concept-library`, branch `claude/course-kit`, commit `5c366ba` (kit/; moved from `76fe300` to `5c366ba` on 2026-12-24 for the Markdown reader, phone fixes and glyph colours, every changed file an unedited kit version, plus the kit's own tests in `tests/`; re-copied on 2026-12-24 from `4b94cb7` for the house style and with private names removed, then moved to `76fe300` for Markdown rendering, first-screen slots and the chart, breadcrumb, text-size and label-colour fixes; this copy's `charts.js` edits were merged three ways onto `76fe300` with base kit `abb3379`; earlier copy `9fcb0c2`; first vendored at `da5a1bb`, re-vendored with scenes, KaTeX maths, components and slides.css, and the changes below merged back on top).

Changes made in this copy (to go back into the kit):

- `fonts/latinmodern-math-subset.woff2` added: Latin Modern Math cut down to the mathematical symbols (∇ ∂ ∫ Σ √ ≈ ∝ ‖ and friends), with its licence (`LICENSE-LatinModernMath.txt`). `site.css` declares it as `Kit Math`.
- `site.css` added: the pieces this course needed that the kit did not have (site navigation in the top line, the sticky "ideas" jump bar on phones, typeset maths, quote cards, scene drawings, slide viewer).
- `charts.js`, shapes for `plane` and `field`: a `dotgrid` shape (thousands of small dots as one path, with larger marked dots), `nohalo` and `lh` on `text` (for text on a dark or rust fill), and `noline` now really removes the outline of a `poly` or `circle` (the old code set a `stroke-width` attribute that the `.s` class overrode).
- `charts.js`, `flow`: boxes grow to hold their text at narrow widths (they were a fixed 74 px tall, so three-line sub-labels spilled out on a phone).
- `charts.js`, `tree`: labels wrap at 8.8 px a character (was 7.4, too hopeful for 17 px Fraunces: long labels ran out of their box on a phone).
- `charts.js`, axes: `y.tickLabels` (as `x.tickLabels` already worked), for a multiplying scale labelled in real units.
- `site.css`, `.kx`: a formula KaTeX sets inside running text scrolls inside itself on a phone instead of pushing the page sideways.
- `site.css`, `dfn`: a dotted underline for a term defined on first use (scripts/story/clarity.py).
