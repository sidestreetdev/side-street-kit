# Type

**Overpass** for all text. **Overpass Mono** for code, numbers in tables, measurements and IDs.

Overpass is based on Highway Gothic, the typeface on American road and street signs.
That is the link to the signpost.

Both fonts are free under the SIL Open Font License. Copies are in `fonts/`, with `OFL.txt`.

## Loading

From Google Fonts:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;800&family=Overpass+Mono:wght@400;600&display=swap" rel="stylesheet">
```

Or self-host the fonts. Copy the `.ttf` files and `OFL.txt` from `fonts/` into a `fonts/` folder next to your CSS file. Then add:

```css
@font-face {
  font-family: "Overpass";
  src: url("fonts/Overpass%5Bwght%5D.ttf") format("truetype");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
  unicode-range: U+0000-00B6, U+00B8-10FFFF;
}
@font-face {
  font-family: "Overpass";
  src: url("fonts/Overpass-Italic%5Bwght%5D.ttf") format("truetype");
  font-weight: 100 900;
  font-style: italic;
  font-display: swap;
  unicode-range: U+0000-00B6, U+00B8-10FFFF;
}
@font-face {
  font-family: "Overpass Mono";
  src: url("fonts/OverpassMono%5Bwght%5D.ttf") format("truetype");
  font-weight: 300 700;
  font-style: normal;
  font-display: swap;
}
```

`%5B` and `%5D` are the square brackets in the file names.

The `unicode-range` lines leave the middle dot (`·`, U+00B7) to the next font, because the dot in Overpass takes no
width in a browser and "Medium · oval" loses a space. Overpass Mono does not have this problem.

The Overpass that Google Fonts serves has the same problem, and the `<link>` cannot set `unicode-range`.
If your app uses middle dots, self-host the fonts.

The tokens give fallbacks:

```css
font-family: var(--ss-font-sans);  /* Overpass, then system UI */
font-family: var(--ss-font-mono);  /* Overpass Mono, then system mono */
```

## Weights

| Use | Weight |
|---|---|
| Body, labels | 400 |
| Buttons, table headers, emphasis | 600 |
| Headings | 800 |
| Sign lettering (the mark) | 800, all caps |

## Sizes

A simple scale. Pick from it rather than inventing sizes.

| Step | Size | Line height | Use |
|---|---|---|---|
| Small | 14px | 1.4 | Captions, footer |
| Body | 16px | 1.5 | Running text |
| Large | 20px | 1.4 | Lead text |
| H3 | 24px | 1.25 | Section titles |
| H2 | 30px | 1.2 | Page sections |
| H1 | 38px | 1.15 | Page title |

## Rules

- Sentence case for headings, buttons and menus. All caps only on the signpost.
- Numbers that line up in columns use Overpass Mono, or `font-variant-numeric: tabular-nums`.
- Keep body text at 16px or above.
- An app may use a different display face for its own mark. Everything else is Overpass.
