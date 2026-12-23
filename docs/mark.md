# The mark

## The corner signpost

A vintage corner street sign, seen from the corner and slightly below.
Two porcelain-style blades cross at right angles on a gray pole.

- **Top blade:** street-sign green, "SIDE STREET" in paper lettering. Always the same.
- **Lower blade:** the app's accent, with the app's name. Ink lettering on ochre and lavender, paper on the rest.
- **Details:** an inner border line and small corner rivets on each blade.
- **Hardware:** a bulky round cap grips the pole under the lower blade.
  A slim, pole-width round connector with thin collars joins the two blades. No ball on top.
- **Pole:** pole gray `#5A5F55` in every version.

The master Side Street logo has a sage lower blade that reads "PROJECTS". It stands for the family, not one app.

![Side Street](../assets/side-street/logo-light.png)

## Files

Each app folder in `assets/apps/<app>/`, and `assets/side-street/`, has:

| File | Use |
|---|---|
| `logo-light.svg/.png` | On paper or any light background |
| `logo-dark.svg/.png` | On ink or any dark background |
| `logo-clear.svg/.png` | No background, for your own layouts |
| `logo-footer.svg/.png` | Tight crop under the pole cap, for app footers |
| `favicon-light.svg`, `favicon-dark.svg` | Browser tab icon, no lettering |
| `favicon-*-32/180/512.png`, `favicon-light.ico` | Tab, Apple touch icon, app icon, legacy |

`assets/side-street/` also has the ss monogram.

## The ss monogram (spare)

Two soft lowercase s shapes, the second tucked behind and dropped a little.
Use it only where the signpost is too small to read and the favicon is not enough, such as a 16px avatar.

Never draw it as a bold or angular capital "SS".

## Sizes

- Full logo: 160px tall or more, so the blade names stay readable.
- Footer mark: 64px tall at the least, 80px is better.
- Favicon: 16px and up. It has no lettering on purpose.

## Do

- Use the files as they are. Regenerate with `scripts/make_marks.py` when something changes.
- Use the light version on light backgrounds and the dark version on dark ones.
- Leave clear space around the mark of at least one blade height.
- Write app names on the blade the way the app spells them. The sign sets them in caps.

## Don't

- Don't recolor the top blade, the pole or the hardware.
- Don't use green on an app blade.
- Don't add a ball finial, a second app blade, arrows, shadows, gradients or outlines.
- Don't stretch, rotate, flip or redraw the perspective by hand.
- Don't put the signpost on a busy photo or a mid-tone background.
- Don't replace an app's own mark with the signpost. The signpost goes in the footer.

## Regenerating

```sh
python3 scripts/make_marks.py                          # everything in palette.json
python3 scripts/make_marks.py --app "new-app" --accent plum
```

The generator draws every shape as a plain polygon in absolute coordinates.
The lettering is real Overpass outlines projected onto the blades.
There are no transforms, `<use>`, clip paths, gradients or live text, so the SVGs render the same everywhere.
