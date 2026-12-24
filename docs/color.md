# Color

All colors live in `tokens/palette.json`. Run `scripts/build_tokens.py` after any change.
It rebuilds the CSS and JSON tokens and the swatches in `assets/swatches/`. It also checks every contrast pair in `docs/contrast.md`.

## Side Street colors

| Name | Hex | Use |
|---|---|---|
| Street-sign green | `#4F6F5A` | Side Street only. The top blade. Never an app accent. |
| Paper | `#F6F3EC` | Light background. Lettering on dark fills. |
| Ink | `#22251F` | Dark background. Body text on paper. Lettering on light fills. |
| Pole gray | `#5A5F55` | The signpost pole and hardware. Muted text and borders on paper. |
| Sage tint | `#DCE4D9` | Soft panels and highlights in light mode. Use ink text on it. |

## The app accent set

Every app takes one accent from this fixed set. The accent fills the app's blade and its buttons.

| Accent | Fill | Lettering on fill | Ratio | App |
|---|---|---|---|---|
| Brick | `#A4553F` | paper | 4.80 | agentsmith |
| Ochre | `#C29A45` | ink | 5.92 | open |
| Slate | `#5B7083` | paper | 4.63 | spec-finder |
| Plum | `#765A78` | paper | 5.41 | open |
| Denim | `#4A6A96` | paper | 5.00 | map-trace |
| Walnut | `#72574A` | paper | 5.96 | Fieldwise |
| Lavender | `#A497C4` | ink | 5.77 | open |

### Picking an accent

1. Take an open accent from the set that fits the app's subject or mood.
2. Two apps never share an accent while both are active.
3. Go outside the set only when every accent is taken, or none fits the app's identity at all.
4. An exception color must be:
   - muted, in the same family as the set (no neon, no pure primaries),
   - clearly different from street-sign green and from every accent in the set,
   - readable at 4.5:1 with paper or ink lettering.
5. Add the exception to `palette.json` and run the build so it gets text tints and a contrast check.

## Fill color and text color

An accent works two ways, and they need different values.

- **Fill:** buttons, blades, selected tabs. Use the fill hex with its lettering color.
  This is the same in light and dark mode.
- **Text:** links, accent text, focus rings. A fill hex is often too dark or too light to read as text,
  so each accent has a text tint for each mode. The tokens switch it for you.

| Accent | Text on paper | Ratio | Text on ink | Ratio |
|---|---|---|---|---|
| Green | `#4F6F5A` | 5.05 | `#7C9381` | 4.69 |
| Brick | `#A4553F` | 4.80 | `#B97E6C` | 4.63 |
| Ochre | `#826B36` | 4.62 | `#C29A45` | 5.92 |
| Slate | `#5B7083` | 4.63 | `#7F8E9B` | 4.62 |
| Plum | `#765A78` | 5.41 | `#9B869A` | 4.64 |
| Denim | `#4A6A96` | 5.00 | `#778EAC` | 4.62 |
| Walnut | `#72574A` | 5.96 | `#9C897E` | 4.65 |
| Lavender | `#706982` | 4.70 | `#A497C4` | 5.77 |

Dark tints are the fill mixed toward paper. Ochre and lavender light tints are the fill mixed toward ink.
Each is the smallest mix that reaches 4.6:1.

## Light and dark mode

| Role | Light | Dark |
|---|---|---|
| Background | paper `#F6F3EC` | ink `#22251F` |
| Surface (panels, cards) | sage `#DCE4D9` | ink lifted 8% `#33352F` |
| Body text | ink | paper |
| Muted text and borders | pole gray `#5A5F55` (5.92) | `#8A8D84` (4.60) |

Green on sage is 4.30:1. That is fine for big headings and signs, not for small text.

### Text on panels

The text tints and the muted color are made for the page background. On `--ss-surface`, most are below 4.5:1.

| Text on `--ss-surface` | Light (sage) | Dark (lifted ink) |
|---|---|---|
| Brick | 4.09, fails | 3.70, fails |
| Ochre | 3.93, fails | 4.73 |
| Slate | 3.95, fails | 3.69, fails |
| Plum | 4.61 | 3.71, fails |
| Denim | 4.26, fails | 3.70, fails |
| Walnut | 5.08 | 3.72, fails |
| Lavender | 4.00, fails | 4.61 |
| Muted text | 5.04 | 3.68, fails |

No accent passes in both modes, and muted text fails in dark mode. For every accent:

- Put links, accent text and muted text on `--ss-bg`.
- Use `--ss-text` for text on `--ss-surface`.

Focus rings need only 3:1, so `--ss-accent-text` works for a ring on a panel.
The build writes the current ratios to `docs/contrast.md`.

## Using the tokens

```html
<html data-accent="denim">
<link rel="stylesheet" href="side-street.css">
```

```css
button.primary { background: var(--ss-accent); color: var(--ss-on-accent); }
a { color: var(--ss-accent-text); }
:focus-visible { outline: 2px solid var(--ss-accent-text); outline-offset: 2px; }
body { background: var(--ss-bg); color: var(--ss-text); font-family: var(--ss-font-sans); }
```

Put `data-accent` (and `data-theme`, if you force a mode) on the `<html>` element.
Dark mode follows the system unless `data-theme="light"` or `data-theme="dark"` is set.
