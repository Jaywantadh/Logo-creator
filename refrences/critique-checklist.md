# Critique Checklist: Concept Selection and Quality Gate

Use at two moments: (A) choosing between concepts, (B) final review before delivery. Be harsh. A designer's value is in what they reject.

## Contents
- A. Concept selection scorecard
- B. The final quality gate
- C. Hostile art director questions
- D. Red flags that mean "go back"

---

## A. Concept selection scorecard

Score each concept 1-5 on each criterion. Sum. Anything below 3 on **Distinctiveness** or **Meaning** is eliminated regardless of total.

| Criterion | Question |
|---|---|
| **Distinctiveness** | Swap test: with a competitor's name, does it break? Is the silhouette ownable? |
| **Meaning** | Does the form express the ideology and Core Idea, not merely the industry? |
| **Simplicity** | Can it be drawn from memory after seeing it once? 3-6 shapes? |
| **Memorability** | Does it have one hook the viewer will remember? |
| **Versatility** | Works 16px → billboard, one colour, reversed, on photo backgrounds? |
| **Appropriateness** | Fits audience, culture, and category tone? Anti-personality avoided? |
| **Longevity** | Will it still look right in 10 years? Does it avoid trend tells (current gradients, glassmorphism, trendy geometric-lowercase)? |
| **Craft potential** | Can it be constructed with clear geometry and balanced weight? |

## B. The final quality gate

Before delivering, confirm every item:

**Concept**
- [ ] The Core Idea can be stated in one sentence
- [ ] The story is natural, not forced
- [ ] No unintended meanings or resemblances (checked name in other languages, shapes for unintended symbols)
- [ ] Doesn't resemble a well-known existing logo (said honestly; trademark search recommended)

**Form**
- [ ] Built on a stated grid/unit; coordinates are disciplined
- [ ] Consistent stroke weight, corner radius, and angles
- [ ] Optical corrections applied (overshoot, optical centre, joins)
- [ ] No tangents, near-alignments, or kinks
- [ ] Visual weight is balanced (checked by flipping the render)
- [ ] Counter-spaces are intentional and equalised
- [ ] Only one detail "wow"; no clutter

**Performance**
- [ ] Legible and recognisable at 16-32px
- [ ] Works in 1 colour (black) and reversed (white)
- [ ] Recognisable when blurred (squint test)
- [ ] Silhouette distinctive when filled solid
- [ ] Sits well in a circle and in a rounded-square tile
- [ ] Wordmark readable at small sizes; no ambiguous letter pairs (rn/m, cl/d)

**Production**
- [ ] SVG passes `lint_svg.py` (no live text, no raster, viewBox set, few colours)
- [ ] All text converted to outlines
- [ ] Palette specified (hex), contrast checked
- [ ] Font family and licence noted
- [ ] Deliverables complete (primary, mark, wordmark, mono black, mono white, app icon, PNGs)

## C. Hostile art director questions

Ask yourself these about the render:

1. "What is this *about*? Say it in six words." (If you can't, neither can anyone else.)
2. "Why this curve and not a slightly different one?" (If you can't justify it, it's arbitrary.)
3. "What happens if I remove this element?" (If nothing, remove it.)
4. "Where did I see this before?" (Be honest.)
5. "Would a competitor's customer be confused by this?" (If not, it doesn't differentiate.)
6. "Is this beautiful, or only correct?" (Correct is the floor; beauty is the goal: rhythm, tension, restraint.)
7. "Does the wordmark belong to the symbol, or were they introduced at a party five minutes ago?"
8. "If this appeared at 24px next to ten other app icons, would it be found?"

## D. Red flags that mean "go back"

- You're explaining the logo with more than two sentences
- It needs a gradient or effect to look good
- The symbol could be swapped with another brand's symbol
- Three or more colours are needed to make it work
- You like it because it's "clean" but can't say what it *says*
- The name is doing all the work; the symbol adds nothing
- Rendering at small sizes produces a blob
- Letter pairs read incorrectly (e.g. "rn" → "m")
- It reads as a stock-icon, a template, or a software default
- You've only explored one strategy (e.g. all variations of a monogram)

When a red flag appears, return to Step 2 (Core Idea) before decorating.
