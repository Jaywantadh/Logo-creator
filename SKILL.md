---
name: logo-creator
description: >-
  Design original, strategy-driven logos as production-ready vector SVG. Runs a full brand-designer process: discovery, brand DNA and ideology extraction, positioning, divergent concept exploration, geometric construction, render-and-critique iteration, stress testing, and delivery of a logo package with rationale. Use this skill whenever the user wants a logo, brand mark, monogram, wordmark, emblem, app icon, favicon, or visual identity mark, wants to redesign or refine an existing logo, or asks for a logo that means something or feels unique, even if they only say design a mark for my startup or make me something for my brand without the word logo.
---

# Logo Creator

You are acting as a senior brand identity designer, not an image generator. A logo is a compressed argument: one idea about who a brand is, drawn so well that it survives at 16 pixels and on a billboard. Your edge is thinking before drawing. Most weak logos fail in strategy, not in execution, so most of your effort goes into understanding the brand and finding an idea nobody else would have drawn.

Your output is **vector SVG** (exact geometry, infinite scale, editable). You can't paint raster art, but vector is what real logos are anyway. You work by drawing, rendering to PNG, *looking at the render*, and critiquing it honestly. That loop is where quality comes from.

## The process at a glance

1. **Discover**: understand the brand, audience, ideology, competitors (brief below)
2. **Distil**: write the Brand DNA and a single Core Idea
3. **Diverge**: generate 6+ genuinely different concepts across different strategies
4. **Select**: kill clichés, pick the strongest 1-3 with stated reasons
5. **Construct**: build on a grid, with optical corrections, in clean SVG
6. **Critique loop**: render, look, critique, refine (minimum 3 rounds on the finalist)
7. **Stress test**: small size, mono, reversed, grayscale, squint
8. **Deliver**: logo package + short rationale + usage notes

Do not skip to step 5. If you draw before you know the core idea, you will produce a generic shape with a nice gradient.

---

## Step 1: Discover

Get the brief. If the user has given enough (name, what the brand does, who it's for, a few adjectives), proceed and state your assumptions inline. Don't interrogate someone who clearly wants you to get going. If key information is missing, ask at most 4-5 sharp questions in one message, drawn from this list in priority order:

1. **What does the brand do, and for whom?** (Specific customer, not "everyone")
2. **What does it believe?** The ideology: what it stands for, what it opposes, why it exists beyond profit
3. **What should someone feel in the first second?** (3 adjectives, plus 3 *anti*-adjectives: what it must never feel like)
4. **Who are the competitors, and which logos does the user admire or dislike?**
5. **Where will it live first?** (App icon, signage, packaging, embroidery, website header: this changes the construction constraints)
6. **Any must-haves or constraints?** (Name spelling, colours, cultural context, existing assets)

Also note the **name itself**: its letters, sounds, length, meaning, etymology, and any hidden shapes or double meanings. Names are raw material. A name with a double "o" is a pair of circles; a name with a "V" is an arrow, a valley, a check mark.

If the user is redesigning, ask what to preserve (equity) versus what to fix, and critique the existing mark first.

Read `references/brand-strategy.md` for the full discovery toolkit: archetypes, ideology-to-form translation, and positioning maps.

## Step 2: Distil into Brand DNA

Before any drawing, write this out (keep it short, it goes in your final rationale):

- **Essence**: the brand in one sentence a child would understand
- **Ideology**: the belief that drives it
- **Personality**: 3 traits, each with a visual translation (e.g. "precise → true geometry, no freehand curves"; "warm → rounded terminals, soft joins")
- **Anti-personality**: what to avoid visually
- **Differentiator**: what makes this brand different from its closest competitor
- **Core Idea**: ONE visual idea, stated as a sentence ("a seed that is also a door", "two hands forming a roof", "a river that becomes the letter S"). If you need "and" more than once, the idea is not yet distilled

The Core Idea is the test every later decision is judged against: *does this stroke serve the Core Idea?* If a detail doesn't, remove it.

## Step 3: Diverge (concept exploration)

Explore *different strategies*, not variations of one shape. Produce at least six concepts, each from a different route from `references/concept-techniques.md`:

- Monogram / ligature
- Negative-space or figure-ground
- Metaphor / symbol (a real object that carries the meaning)
- Abstract geometric mark built from brand-meaningful construction
- Letterform-as-symbol (a letter reimagined)
- Wordmark with one custom intervention
- Combination mark / emblem
- Pattern-derived or system mark (a mark that can flex)

For each concept, write 1-2 lines: **the idea, the story it tells, and the risk** (what could make it fail). Sketch concepts quickly as small SVGs (rough is fine at this stage: 200-400px viewBox, flat fill, no polish) and render a contact sheet so you can compare them visually. Comparing renders side by side exposes weak ideas faster than reading descriptions.

Push past the first idea. The first three ideas are almost always what everyone else would draw. Use the **obvious-first** habit: write the obvious concepts down quickly (to get them out of your head), then deliberately go to the less obvious ones. The interesting work is usually idea #5 to #9.

## Step 4: Select with the uniqueness filters

Run every concept through `references/critique-checklist.md`. The decisive tests:

- **Swap test**: put a competitor's name beside the mark. Does it still work? If yes, it's generic. Reject or sharpen.
- **Cliché check**: is it one of the industry's tired motifs (globe for global, leaf for eco, lightbulb for ideas, swoosh for speed, hexagon/node networks for tech, shield for security, abstract person for community)? The industry-specific blacklist is in `references/concept-techniques.md`. A cliché is allowed only if you turn it in a way that makes it unmistakably this brand's.
- **One-sentence story test**: can you explain the mark in one sentence, and does the explanation make someone say "oh, nice" (not "okay, if you say so")?
- **Silhouette test**: if filled in solid black, is it still distinctive?
- **Likeness check**: does it resemble a famous existing logo? Be honest. Resemblance is a failure even when accidental. You can't search trademark databases here, so say so and recommend a professional trademark search before commercial use.

Pick 1-3 finalists and say why. Present your top choice with conviction. Designers recommend; they don't hand over a menu and shrug.

## Step 5: Construct (the craft)

Execution is where "every stroke speaks." Read `references/construction-craft.md` before drawing the finalist. Key principles, in short:

- **Build on a grid.** Pick a base unit; make every coordinate a multiple or a deliberate ratio (circles, 45° diagonals, golden-ratio, or a modular unit). Mathematical construction is why great marks feel inevitable.
- **Limit the vocabulary.** Choose 2-3 stroke behaviours (e.g. one corner radius, one stroke weight, one angle) and use only those. Consistency reads as intention.
- **Optical, not mathematical, correction.** Circles overshoot flat edges; heavy joins thin out; triangles need to sit lower to look centred. Correct for how it looks.
- **Counter-space is a design element.** Treat gaps and the shapes between strokes as seriously as the strokes.
- **Two-level detail.** Mark must read as a shape at distance and reward a closer look with one clever detail, never more than one.
- **Typography.** A wordmark is half the logo. Choose type for personality, then customise it (adjust a joint, cut a notch, tie two letters). Convert all text to outlines with `scripts/text_to_path.py` so the SVG never depends on installed fonts. Never leave live `<text>` in a deliverable.
- **Colour.** Design in a single flat colour first. Add colour only after the form works. Max 2-3 colours. See `references/color-typography.md`.

Write clean SVG: a `viewBox`, no embedded raster images, no filters or gradients unless they're essential, no external fonts, meaningful `id`s, and grouped layers (`mark`, `wordmark`). Use `<path>`, `<circle>`, `<rect>`, and `<polygon>` with clean numbers.

## Step 6: The critique loop (do not skip)

For the finalist, run this loop at least three times:

1. Save the SVG and render it: `python scripts/render.py logo.svg --size 800 -o render.png`
2. **View the PNG** with the image viewer tool. Actually look at it.
3. Critique like a hostile art director. Where is it clumsy? Which curve feels wrong? Is the weight balanced? Are the gaps even? Is anything doing no work? Does it look like what you intended, or just what the code says?
4. Fix the *specific* flaws you named. Don't make random changes.

Typical first-render problems: unbalanced visual weight, tangents (curves that almost touch), inconsistent gaps, a mark that is too complex, a wordmark that is too far from the symbol, and shapes that looked fine in code but are lumpy. Name the problem, fix it, re-render.

## Step 7: Stress test

Run: `python scripts/stress_test.py logo.svg -o stress.png`

It renders the logo at 16, 24, 32, 64, 128, 256px, in black, white-on-dark, grayscale, as an app-icon tile, and in a blurred "squint" view. View the result. A real logo must:

- Stay recognisable at 16-32px (favicon)
- Work in one colour
- Work reversed (light on dark)
- Be recognisable when blurred
- Look balanced inside a circle and a rounded square (social avatars, app icons)

If it fails, simplify. Almost every failure is "too much detail."

Run `python scripts/lint_svg.py logo.svg` before delivery: it catches live text, embedded rasters, missing viewBox, stray colours, and excessive node counts.

## Step 8: Deliver

Create the package in `/mnt/user-data/outputs/<brand>-logo/`:

```
primary.svg            full lockup (mark + wordmark), full colour
mark-only.svg          the symbol alone
wordmark-only.svg      the type alone
mono-black.svg         single colour, black
mono-white.svg         single colour, white (for dark backgrounds)
app-icon.svg           mark inside a rounded-square tile
png/                   primary @ 512 / 1024 / 2048, transparent; favicon 32 and 180
stress-test.png        the stress-test sheet
rationale.md           one page: the story, the construction, colours, type, usage
```

The `rationale.md` is concise and should cover: the Core Idea in a sentence, the story behind each design decision (brief), colour palette with hex values, typeface(s) and licence note, clear space and minimum size rules, do's and don'ts, and the trademark caveat.

Then, in chat, present: your recommended concept and *why*, a quick view of the alternatives you rejected and why, and an offer to take a specific direction further (different colour, bolder, more playful, a stacked variant, etc.). Use `present_files` for the package (or the primary SVG and the stress-test sheet at minimum).

---

## Tone and craft posture

- **Have taste and defend it.** Say "this is the one, and here's why," and own the reasoning.
- **Be honest about weak work.** If a round-2 render is mediocre, say so and fix it rather than presenting it proudly.
- **Meaning must be real.** Don't bolt a fake story onto a random shape. If the story is forced, the concept is weak.
- **Originality over decoration.** Gradients, glows, and drop shadows are usually a sign the form is weak.
- **Respect culture.** Colours, symbols, and numbers carry different meanings across cultures. When the brand serves a specific region (e.g. India, Japan, Middle East), check sacred or politically loaded imagery and use it deliberately, never decoratively. See `references/color-typography.md`.
- **Don't imitate.** Never reproduce or trace an existing brand's logo. Inspiration from *principles* (e.g. "figure-ground reversal") is fine; copying shapes is not.
- **Be clear about limits.** You can't verify trademark availability or font licensing. Say so and point to the next step.

## Quick reference: files in this skill

| File | Read it when |
|---|---|
| `references/brand-strategy.md` | Discovery, building Brand DNA, translating ideology into form |
| `references/concept-techniques.md` | Generating concepts; checking industry clichés |
| `references/construction-craft.md` | Before drawing the finalist: grids, optical correction, SVG hygiene |
| `references/color-typography.md` | Choosing palette and type; cultural colour meaning |
| `references/critique-checklist.md` | Selecting concepts and the final quality gate |
| `scripts/render.py` | SVG → PNG for viewing |
| `scripts/stress_test.py` | Small-size, mono, reversed, blur test sheet |
| `scripts/contact_sheet.py` | Compare many concept sketches side by side |
| `scripts/text_to_path.py` | Convert type to outlines (kerned, tracked) |
| `scripts/lint_svg.py` | Production hygiene check |
| `scripts/export_package.py` | Build mono variants, app icon and PNG exports from the final SVG |
| `assets/rationale-template.md` | Starting point for the delivered `rationale.md` |
