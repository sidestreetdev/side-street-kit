# Side Street

Side Street is the shared home for my hobby apps and side projects.
Each app keeps its own personality. They share a few quiet things so they read as one family.

**Mission:** Small, useful tools built on the side, with care.

Use this repo when you start a new app, or when you bring an old one in line.

![The Side Street marks](assets/preview.png)

## What's here

| Path | What it is |
|---|---|
| `docs/core-and-voice.md` | Mission, personality and how we write |
| `docs/color.md` | Palette, the fixed accent set, app assignments, dark mode |
| `docs/type.md` | Overpass and Overpass Mono, sizes and weights |
| `docs/mark.md` | The corner signpost, the ss monogram, do's and don'ts |
| `docs/app-recipe.md` | The shared base every app uses, with a footer snippet |
| `docs/apply-checklist.md` | Step by step for a new or existing app |
| `docs/contrast.md` | Every contrast ratio, generated |
| `tokens/palette.json` | The one place colors are defined |
| `tokens/side-street.css` | CSS custom properties, light and dark |
| `tokens/side-street.json` | The same tokens as JSON |
| `assets/side-street/` | Master logo, favicon, ss monogram |
| `assets/apps/<app>/` | Each app's signpost logo, footer mark and favicon |
| `fonts/` | Overpass and Overpass Mono (SIL Open Font License) |
| `scripts/` | Token builder, contrast check, mark generator |
| `skill/apply-side-street/SKILL.md` | A Claude skill that applies the kit to an app |

## Common jobs

Set up the tools once:

```sh
python3 -m pip install -r scripts/requirements.txt
```

`make_marks.py` needs the cairo library to write PNG and ICO files. On a Mac, install it with Homebrew:

```sh
brew install cairo
```

If Python reports `no library called "cairo" was found`, set the Homebrew library path when you run the script:

```sh
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib python3 scripts/make_marks.py
```

Make the mark for a new app:

```sh
python3 scripts/make_marks.py --app "new-app" --accent ochre
```

Change a color, then rebuild the tokens and the contrast report:

```sh
python3 scripts/build_tokens.py
python3 scripts/make_marks.py
```

Add the new app to `tokens/palette.json` (the `app` field on its accent) so the assignment is on record.

## The apps today

| App | Accent |
|---|---|
| agentsmith | brick |
| spec-finder | slate |
| Fieldwise | walnut |
| map-trace | denim |
| (open) | ochre, plum, lavender |
