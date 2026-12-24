# App recipe: the shared base

Side Street apps share a base and keep their own character.

## Shared by every app

1. **Type:** Overpass for text, Overpass Mono for code and numbers. See `type.md`.
2. **Backgrounds:** paper in light mode, ink in dark mode. Sage or the lifted ink for panels.
   Text on a panel uses `--ss-text`. Links, accent text and muted text go on the page background. See `color.md`.
3. **Action color:** the app's accent from the fixed set, for primary buttons, links, selected states and focus rings.
   Fill and lettering come from `--ss-accent` and `--ss-on-accent`. Text and rings use `--ss-accent-text`.
4. **Footer:** the app's signpost footer mark and the line "A Side Street project".
5. **Voice:** plain, calm, sentence case. See `core-and-voice.md`.
6. **Light and dark mode:** both, following the system by default.

## Kept by each app

- Its own mark and app icon, if it has one.
- Layout and navigation.
- Shapes: pill or square buttons, corner radius, card style.
- Status colors, such as hazard red or a warning amber. These are for meaning, not decoration.
- Illustrations and imagery.

If an app has no mark of its own, its favicon is the signpost favicon from `assets/apps/<app>/`.

## Footer

Copy the app's `logo-footer.svg` into the app. Then:

```html
<footer class="ss-footer">
  <img src="/side-street-footer.svg" alt="" width="120" height="80">
  <p>A Side Street project</p>
</footer>
```

```css
.ss-footer {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 24px 16px;
  border-top: 1px solid var(--ss-border);
  color: var(--ss-muted);
  font: 400 14px/1.4 var(--ss-font-sans);
}
.ss-footer img { height: 80px; width: auto; }
```

The image is decorative because the line next to it says the same thing, so its `alt` is empty.

## Example: Fieldwise

Fieldwise already has a style called Sunrise Pasture.

| Part | Now | With the shared base |
|---|---|---|
| Action color | pasture green | walnut |
| Headings | Nunito ExtraBold | Overpass 800 |
| Body | system font | Overpass 400 |
| Sun-over-hills mark and icon | keep | keep |
| Pill buttons, rounded cards, 44px targets | keep | keep |
| Hazard colors | keep | keep |
| Footer | none | walnut signpost + "A Side Street project" |

Pasture green moves out of buttons because street-sign green belongs to Side Street.
It can stay in the sun mark and illustrations.
