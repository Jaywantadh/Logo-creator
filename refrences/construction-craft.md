# Construction Craft: Making Every Stroke Intentional

This is where a good idea becomes a great mark. Read before drawing the finalist.

## Contents
1. Set the system before you draw
2. Grids and proportion
3. Optical corrections
4. Curves, corners, and joins
5. Balance, weight, and counter-space
6. Wordmark and lockup craft
7. SVG hygiene and coordinate discipline
8. Common failures and fixes
9. SVG patterns that work

---

## 1. Set the system before you draw

Decide these *first* and write them down as a comment at the top of the SVG:

- **Base unit** `u` (e.g. 10 in a 200×200 viewBox; everything is a multiple of u)
- **Stroke weight** (one value, or a defined ratio such as 1× and 2×)
- **Corner behaviour** (all sharp, or one radius value everywhere)
- **Angle set** (e.g. only 0°, 45°, 90°; or 0° and 30°)
- **Allowed shapes** (e.g. circles and quarter-arcs only)

A mark built from a tiny, consistent vocabulary looks designed. A mark made from ad-hoc coordinates looks accidental, even if the viewer can't say why.

## 2. Grids and proportion

- **Square/modular grid**: every anchor on a multiple of u. Simple, strong, great for geometric and tech/modern marks.
- **Circle grid (compass-built)**: construct from circles of radii in a ratio (1 : 2 : 3, or 1 : 1.5). Tangent circles create naturally harmonious curves. Great for organic/curvy marks.
- **Isometric / 30° grid**: dimensional or architectural feel.
- **Golden ratio (1 : 1.618)**: use for sizing relationships (bowl vs stem, mark vs wordmark height) as a starting point, then adjust by eye. Don't worship it; it's a tool, and a mark that merely *claims* golden-ratio construction but looks off is worse than one built honestly by eye.
- **Root rectangles / simple ratios (1:2, 2:3, 3:4)**: reliable for lockups.

Keep key alignments: mark height to wordmark x-height or cap-height; baselines shared; gap between mark and wordmark = a clear unit (e.g. the width of a letter stem, or the height of a lowercase counter).

Draw a faint construction layer while working (render it for yourself, remove it from the deliverable): circles, centre lines, angles. Looking at the construction reveals when something is 1px off.

## 3. Optical corrections

The eye is not a ruler. Compensate:

- **Round shapes overshoot** flat alignments: a circle, to look the same height as a square, should be ~2-4% larger and extend slightly past the baseline and cap line.
- **Triangles / pointed shapes** need to sit slightly lower or be larger to look balanced beside rectangles; points visually "pull in."
- **Optical centre sits above geometric centre** (~2-3% higher). A symbol placed at exact centre of a tile looks like it sinks.
- **Horizontal strokes look thicker than vertical ones** of the same width; thin horizontals by ~5-10% in type-like constructions.
- **Joins and intersections get heavy**: where strokes meet or curves merge into stems, the area looks darker. Notch, thin, or cut the join slightly.
- **Diagonals** need slightly more weight than expected to look equal to verticals.
- **White space unevenness**: gaps between elements should *look* equal. A gap beside a round shape needs to be tighter than beside a straight edge.
- **Asymmetric mass**: a symmetric mark with one heavier side looks like it's tipping; shift or resize to balance by visual weight, not by coordinates.

## 4. Curves, corners, and joins

- **Smooth curves have continuous curvature.** In SVG, use cubic Béziers (`C`/`S`) with control handles collinear at joins to avoid "kinks." A common clean form: handles about 0.55 × radius long for quarter-circle approximations (the 0.5523 constant).
- **Use true arcs (`A`) where geometry is truly circular**; use Béziers for organic shapes.
- **Avoid tangents**: curves or edges that *almost* touch create visual tension that reads as error. Either overlap clearly or separate by a deliberate gap.
- **Avoid near-parallels and near-alignments**: if two edges are within ~2% of aligning, align them exactly.
- **Corners**: sharp = precise, aggressive, technical. Rounded = friendly, soft. Choose one radius and stay with it; mixing sharp and round is intentional only when it carries meaning.
- **Terminals** (stroke ends): flat, round, or angled-cut. Angled cuts at a consistent angle feel crafted. Don't mix without a reason.
- **Stroke versus outline**: for a deliverable, convert strokes to filled paths where the design depends on stroke caps/joins, so it scales and edits predictably. For simple uniform-stroke marks, `stroke-linecap`/`stroke-linejoin` are fine, but also provide an outlined version.

## 5. Balance, weight, and counter-space

- **Visual weight**: bigger, darker, more complex, more saturated, and higher-contrast elements weigh more. Balance a heavy mass with a smaller element farther from the centre (like a seesaw).
- **Counter-space is half the logo.** Make counters (enclosed or semi-enclosed white areas) shapely and not accidental. Equalise repeating counters.
- **Negative space discipline**: if the concept uses figure-ground, test both readings; the hidden shape must be clean, not formed by awkward leftovers.
- **Breathing room inside the mark**: the smallest gap must survive at 16px. Rule of thumb: minimum internal gap ≥ 1/20 of the mark's width. Smaller gaps fill in when scaled down.
- **Ratio of detail**: one focal moment per mark. If you have two "clever" details, delete one.

## 6. Wordmark and lockup craft

**Choosing type**
- Match type personality to brand personality (see `color-typography.md`), then customise.
- Prefer fonts with open licences (SIL OFL, Apache) when delivering; note the font name and licence in the rationale. For uniqueness, always make at least one custom modification.
- Avoid overused defaults (plain Helvetica/Arial/Montserrat/Poppins/Lobster/Papyrus-class choices) unless heavily modified or part of a deliberate stance.

**Spacing (kerning and tracking)**
- Kern by *area*, not distance: the white space between letter pairs should feel equal. Pairs like "AV", "To", "LT" need tightening; "nn", "ll" need less.
- Check the word upside-down or squinting; uneven spots (holes or clumps) jump out.
- All-caps wordmarks need extra tracking (+4% to +12%); lowercase usually less. Large display sizes want tighter tracking than small.
- Test pairs for "rn" ≈ "m", "cl" ≈ "d", "vv" ≈ "w", "Il1" confusion.

**Customisation ideas (choose one)**
- Cut or shift a joint (the crossbar of an A, the bowl of a P)
- Join two letters via a shared stroke
- Replace a counter with the symbol
- Unify terminals to one angle cut
- Unify stroke endings with the symbol's geometry (the wordmark should "borrow" the mark's corner radius and angles)

**Lockups**
- Provide horizontal (mark left), stacked (mark above), and mark-only at minimum.
- Mark height relative to wordmark: commonly 1.0-2.0× the cap height horizontally; make the choice deliberate.
- Gap between mark and wordmark: one clear unit; clear space around the whole lockup ≥ the height of the mark's key element (e.g. one "x").
- Check the lockup at small size: the wordmark must stay legible, which often means heavier weight or looser tracking than looks best large.

**Convert text to outlines**: use `scripts/text_to_path.py`. It uses real font outlines, supports kerning, and tracking, so the SVG is font-independent.

## 7. SVG hygiene and coordinate discipline

- Use `viewBox="0 0 W H"` (square for marks; padding of ~10% inside). No fixed `width`/`height` required, though adding them is fine.
- Round coordinates to 2 decimals max; prefer integers on the grid.
- Group semantically: `<g id="mark">`, `<g id="wordmark">`.
- Use `fill` only (no hidden strokes), unless intentionally stroke-based.
- Use `fill-rule="evenodd"` for compound shapes with holes, or build holes with opposite path winding.
- Avoid `<clipPath>`/`<mask>` when a boolean-style path works. Masks fail in some design tools and print workflows. If you need subtraction, construct the resulting path or use `evenodd`.
- Avoid `<filter>`, `<image>`, `<style>` tags, external references, and embedded fonts.
- Define colours via a few `fill="#hex"` values; list them in comments.
- Keep path node counts low. Fewer nodes, smoother curves. If a path has 200 nodes for a simple shape, it's wrong.

## 8. Common failures and fixes

| Symptom in render | Likely cause | Fix |
|---|---|---|
| Looks lumpy or amateur | Arbitrary Bézier handles | Rebuild from arcs/circles; align handles |
| Feels unbalanced | Visual weight skewed | Shift/resize an element; test in a mirror (flip the render) |
| Details vanish at 32px | Gaps/strokes too thin | Thicken, merge, or remove detail |
| Looks generic | No specific idea | Return to Core Idea; add specificity |
| Too busy | Multiple "clever" moves | Keep one; delete the rest |
| Wordmark and symbol clash | Different geometry languages | Share corner radius, stroke weight, angle |
| Feels cold | All hard geometry | Soften one element; warm colour; round terminals |
| Feels childish | Overly round + primary colours + thick | Reduce roundness, refine proportions, mute palette |
| Hidden shape is strained | Negative space forced | Redraw to make both shapes clean or drop the trick |
| Mark looks off-centre in a tile | Geometric centring | Shift optically (up ~2-3%) |

**Tip**: Flip the render horizontally and vertically when critiquing. Flaws in balance and curve quality become obvious when the image is unfamiliar.

## 9. SVG patterns that work

**Circle-built mark with a cut** (even-odd subtraction):
```svg
<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <path fill="#111" fill-rule="evenodd"
    d="M100 20 a80 80 0 1 0 0.01 0 Z   M100 60 a40 40 0 1 1 -0.01 0 Z"/>
</svg>
```

**Quarter-circle arc module** (repeatable, grid-based):
```svg
<path d="M0 0 H40 A40 40 0 0 1 0 40 Z"/>
```

**Rotational repeat** (use `<use>` for compactness during exploration; flatten into paths for deliverable if the target tool struggles with transforms):
```svg
<defs><path id="petal" d="M100 100 C100 60 130 40 160 40 C160 70 140 100 100 100Z"/></defs>
<use href="#petal"/>
<use href="#petal" transform="rotate(90 100 100)"/>
<use href="#petal" transform="rotate(180 100 100)"/>
<use href="#petal" transform="rotate(270 100 100)"/>
```

**Continuous stroke mark** (check joins at high zoom; outline for delivery):
```svg
<path d="M40 140 C40 60 160 60 160 140 S100 180 100 100"
  fill="none" stroke="#111" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
```

**Tile for app icon** (optical centre, mark ≈ 60% of tile):
```svg
<rect width="200" height="200" rx="44" fill="#111"/>
<g transform="translate(40 36) scale(0.6)"> <!-- note: shifted up for optical centring -->
  <!-- mark here -->
</g>
```
