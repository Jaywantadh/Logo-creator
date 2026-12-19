# Colour and Typography for Logos

## Contents
1. Colour method
2. Colour meaning (and its limits)
3. Cultural sensitivity
4. Palette construction
5. Contrast and accessibility
6. Type classification and personality
7. Pairing and customising type
8. Licensing

---

## 1. Colour method

1. **Form first.** The mark must work in one flat colour before it earns colour.
2. **Start from the brand's world**, not from a colour wheel: materials, landscape, ingredients, craft pigments, architecture, light. A tea brand from Darjeeling may draw on wet slate, new leaf, and steam; not "tea green".
3. **Find the gap**: what colours does the competitive set dominate? Move to an adjacent hue, a different saturation, or a different value (light vs dark) that still fits the ideology.
4. **Limit**: 1 primary + 1 accent maximum for the logo itself; a supporting neutral. More colours = more cost, less recognition.
5. **Specify precisely**: hex, plus RGB and (if print matters) approximate CMYK/Pantone references. Note that screen-to-print conversions shift; recommend a print proof.

## 2. Colour meaning (use as a starting hypothesis, not a rule)

Colour associations vary by context, industry, and culture. Use these as prompts for choices you can defend.

| Colour | Common associations | Handle with care |
|---|---|---|
| Red | Energy, urgency, passion, appetite | Alarm, danger; very common in food/retail |
| Orange | Warmth, friendliness, creativity | Cheapness if oversaturated |
| Yellow | Optimism, clarity, attention | Low contrast on white; anxiety if sharp |
| Green | Growth, nature, health, money (in some markets) | Overused for "eco"; many hues carry different meanings |
| Teal / turquoise | Calm precision, modern wellness | Can read as generic "SaaS" |
| Blue | Trust, stability, intelligence | Most overused in finance/tech; navy = authority, bright = friendly |
| Purple | Luxury, imagination, spirituality | Can read feminine/mystical; deep plum = refined |
| Pink | Care, play, softness; magenta = bold | Perceived as gendered in some markets |
| Brown / earth | Craft, reliability, organic | Can look dated unless elevated |
| Black | Sophistication, power, minimalism | Heavy; needs breathing room |
| White / cream | Purity, simplicity, space | Needs contrast partner |
| Gold / metallic | Prestige | Hard to reproduce flat; tacky if gradient-heavy. Use a flat ochre/brass tone instead |
| Grey | Neutrality, technical | Dull unless carefully chosen |

Prefer *specific, unusual hues* over named defaults: a muted oxide red, ink-blue-black, saffron-leaning amber, lichen green, bone, clay. Specific tones feel authored.

## 3. Cultural sensitivity

- **India**: saffron/orange, white, and green carry national and sometimes religious or political associations; red signals auspiciousness (weddings), white can mean mourning in some contexts, and deity or religious imagery requires real knowledge and respect. Paisley, mandala, lotus, rangoli, and Devanagari/regional-script forms are rich resources, but handle with research to avoid cliché or misuse. If using a script (Devanagari, Tamil, etc.), ensure correct glyph shaping; do not fake it. Use shaping engines (see `scripts/text_to_path.py` with HarfBuzz).
- **East Asia**: red = luck/prosperity (China), white = mourning in many contexts, numbers 4 (death) and 8 (fortune) carry weight, and characters must be correct; have a native speaker check.
- **Middle East**: green carries religious significance; calligraphic forms are meaningful and must be accurate; avoid placing sacred text in commercial logos.
- **Western markets**: strong colour-industry conventions (blue banks, green organic, red fast food).
- **Always check**: unintended symbols (a form resembling a swastika, a hate symbol, a rude gesture, or a religious icon in the wrong context), and meanings of the brand name in other languages.

## 4. Palette construction

Build a small, usable system:

- **Primary** (the logo colour)
- **Secondary / accent** (optional; supporting)
- **Neutral dark** (not pure black unless intended: a tinted ink like `#14110F` or `#101820` feels more crafted)
- **Neutral light** (a tinted off-white such as `#F6F1E9` instead of `#FFFFFF`)

Give each: name (evocative), hex, RGB, and role. Provide a **reversed** version (what colour the logo becomes on the dark neutral) and a **one-colour** version.

Harmony starting points: analogous (calm), complementary (tension, high energy), split-complementary (balanced vibrancy), monochrome with a single accent (modern, restrained). The best brand palettes often have one "surprise" colour used sparingly.

## 5. Contrast and accessibility

- Logos aren't strictly bound by WCAG, but legibility matters: aim for contrast ratio ≥ 4.5:1 between wordmark and background for typical uses; ≥ 3:1 for large symbols.
- Check the mark in grayscale: if two colours become the same grey, the distinction relies on hue alone and will fail for colour-blind viewers and in print. Use `scripts/stress_test.py` to check.
- Avoid red/green as the sole differentiator.

## 6. Type classification and personality

| Class | Personality | Good for | Watch out |
|---|---|---|---|
| Humanist sans | Friendly, honest, readable | Health, education, community | Generic if untouched |
| Geometric sans | Modern, clean, optimistic | Tech, startups, design | Overused; cold if all-lowercase and monoweight |
| Grotesque / neo-grotesque | Neutral, serious, versatile | Corporate, editorial | Bland |
| Transitional/old-style serif | Warm, literary, trusted | Publishing, hospitality, craft | Looks dated if default |
| High-contrast didone | Fashion, luxury, drama | Luxury, beauty, editorial | Hairlines vanish at small sizes |
| Slab serif | Sturdy, industrial, vintage | Craft, outdoors, food | Can feel retro-kitsch |
| Display / stencil / inline | Distinct, characterful | Entertainment, events | Limited versatility |
| Monospace | Technical, honest, developer | Dev tools, labs | Wide; limited warmth |
| Script (formal) | Elegant, personal, ceremonial | Weddings, patisserie, boutiques | Legibility; clichéd flourish |
| Script (brush/hand) | Casual, human, artisanal | Food, lifestyle | Often looks stock; requires real craft |
| Blackletter | Heritage, rebellion | Brewing, streetwear, music | Strong connotations; handle context carefully |
| Variable/experimental | Innovation, editorial edge | Culture, art, avant-garde | Can feel gimmicky |

Weight, width, and contrast say as much as class. Light + wide + tracked-out = calm, premium. Heavy + condensed + tight = loud, urgent.

## 7. Pairing and customising type

- A logo usually needs **one** typeface. A supporting tagline font is secondary and shouldn't compete.
- When pairing (name + descriptor), pair by contrast of *role*: bold display name + light, widely tracked small-caps descriptor.
- **Customise** at least one letterform or join. Examples: remove a serif, flip a counter, extend a stem into the symbol, replace a dot with the mark, unify all terminals to a signature angle.
- For non-Latin scripts: use fonts with proper OpenType shaping; use `uharfbuzz` via `text_to_path.py`; keep stroke weight and style consistent across scripts in bilingual lockups.

## 8. Licensing

- Prefer fonts under SIL Open Font License or Apache 2.0 for delivered logos; they're free for commercial use and can be modified and outlined.
- Many fonts in `/usr/share/fonts/truetype/google-fonts` are OFL, but **verify the licence** of the specific family before delivery.
- Once converted to outlines, the logo contains no live font. Still, state the font family and licence in `rationale.md`, because brand collateral will need it.
- Don't use commercial fonts the user doesn't own. If a user asks for a specific commercial font, say that they must hold a licence.
