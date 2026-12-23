# Side Street

Side Street is the shared home for my hobby apps and side projects.
Each app keeps its own personality. They share a few quiet things so they read as one family.

Use this repo when you start a new app, or when you bring an old one in line.

**Not a Side Street app?** This is the brand kit for my own apps. You can reuse the code, docs, color tokens and skill, but not the names, logos or marks. See [License](#license).

**Mission:** Small, useful tools built on the side, with care.

## Logo

The logo is a corner street sign. The top blade always reads "SIDE STREET". The lower blade carries the app's name and accent.

| Light | Dark | Clear | Footer |
|---|---|---|---|
| <img src="assets/side-street/logo-light.svg" alt="Side Street logo on paper" width="190"> | <img src="assets/side-street/logo-dark.svg" alt="Side Street logo on ink" width="190"> | <img src="assets/side-street/logo-clear.svg" alt="Side Street logo with no background" width="190"> | <img src="assets/side-street/logo-footer.svg" alt="Side Street footer mark" width="190"> |
| For light backgrounds | For dark backgrounds | No background, for your own layouts | Tight crop, for app footers |

Each logo comes as SVG and as PNG, 1200px wide.

## Favicon

The favicon has no lettering, so it stays clear at small sizes. The ss monogram is a spare for the smallest sizes.

| Favicon, light | Favicon, dark | Monogram | Monogram, dark |
|---|---|---|---|
| <img src="assets/side-street/favicon-light.svg" alt="Side Street favicon on paper" width="72"> | <img src="assets/side-street/favicon-dark.svg" alt="Side Street favicon on ink" width="72"> | <img src="assets/side-street/monogram.svg" alt="ss monogram on green" width="72"> | <img src="assets/side-street/monogram-dark.svg" alt="ss monogram on ink" width="72"> |

Each one comes as SVG and as PNG at 32px, 180px and 512px. The light favicon also comes as ICO.

See [the mark guide](docs/mark.md) for sizes, do's and don'ts.

## Primary colors

| Name | Hex | Color |
|---|---|---|
| Street-sign green | `#4F6F5A` | <img src="assets/swatches/green.svg" alt="Green swatch" width="120"> |
| Paper | `#F6F3EC` | <img src="assets/swatches/paper.svg" alt="Paper swatch" width="120"> |
| Ink | `#22251F` | <img src="assets/swatches/ink.svg" alt="Ink swatch" width="120"> |
| Pole gray | `#5A5F55` | <img src="assets/swatches/pole.svg" alt="Pole swatch" width="120"> |
| Sage tint | `#DCE4D9` | <img src="assets/swatches/sage.svg" alt="Sage swatch" width="120"> |

Street-sign green belongs to Side Street. Do not use it as an app accent.

## Secondary accents

Each app takes one accent from this set.

| Name | Hex | Color |
|---|---|---|
| Brick | `#A4553F` | <img src="assets/swatches/brick.svg" alt="Brick swatch" width="120"> |
| Ochre | `#C29A45` | <img src="assets/swatches/ochre.svg" alt="Ochre swatch" width="120"> |
| Slate | `#5B7083` | <img src="assets/swatches/slate.svg" alt="Slate swatch" width="120"> |
| Plum | `#765A78` | <img src="assets/swatches/plum.svg" alt="Plum swatch" width="120"> |
| Denim | `#4A6A96` | <img src="assets/swatches/denim.svg" alt="Denim swatch" width="120"> |
| Walnut | `#72574A` | <img src="assets/swatches/walnut.svg" alt="Walnut swatch" width="120"> |
| Lavender | `#A497C4` | <img src="assets/swatches/lavender.svg" alt="Lavender swatch" width="120"> |

See [the color guide](docs/color.md) for lettering colors, text tints and dark mode.
See [the app recipe](docs/app-recipe.md) for how an app uses the logo, colors and type.

## What's here

| Path | What it is |
|---|---|
| [`docs/core-and-voice.md`](docs/core-and-voice.md) | Mission, personality and how we write |
| [`docs/color.md`](docs/color.md) | Palette, the fixed accent set, app assignments, dark mode |
| [`docs/type.md`](docs/type.md) | Overpass and Overpass Mono, sizes and weights |
| [`docs/mark.md`](docs/mark.md) | The corner signpost, the ss monogram, do's and don'ts |
| [`docs/app-recipe.md`](docs/app-recipe.md) | The shared base every app uses, with a footer snippet |
| [`docs/apply-checklist.md`](docs/apply-checklist.md) | Step by step for a new or existing app |
| [`docs/contrast.md`](docs/contrast.md) | Every contrast ratio, generated |
| [`tokens/palette.json`](tokens/palette.json) | The one place colors are defined |
| [`tokens/side-street.css`](tokens/side-street.css) | CSS custom properties, light and dark |
| [`tokens/side-street.json`](tokens/side-street.json) | The same tokens as JSON |
| [`assets/side-street/`](assets/side-street/) | Master logo, favicon, ss monogram |
| [`assets/apps/<app>/`](assets/apps/) | Each app's signpost logo, footer mark and favicon |
| [`assets/swatches/`](assets/swatches/) | One color swatch per palette color, generated |
| [`fonts/`](fonts/) | Overpass and Overpass Mono (SIL Open Font License) |
| [`scripts/`](scripts/) | Token builder, contrast check, mark generator |
| [`skills/apply-side-street/SKILL.md`](skills/apply-side-street/SKILL.md) | A Claude skill that applies the kit to an app |
| [`.claude-plugin/`](.claude-plugin/) | Makes this repo a Claude Code plugin and marketplace |
| [`LICENSE`](LICENSE), [`NOTICE.md`](NOTICE.md) | The MIT License, and what it does not cover |

## Common jobs

Run every shell command from the root of a clone of this repo.

### Set up the tools once

Install [uv](https://docs.astral.sh/uv/) and the cairo library. `make_marks.py` uses cairo to write PNG and ICO files. On a Mac, use Homebrew:

```sh
brew install uv cairo
```

Install the Python packages. This command creates a virtual environment in `.venv/`:

```sh
uv sync
```

Build the tokens and marks to make sure that the setup works:

```sh
uv run scripts/build_tokens.py
uv run scripts/make_marks.py
```

If Python reports `no library called "cairo" was found`, set the Homebrew library path when you run the script:

```sh
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib uv run scripts/make_marks.py
```

### Install the Claude skill once

In Claude Code, add this repo as a marketplace and install the plugin:

```
/plugin marketplace add sidestreetdev/side-street-kit
/plugin install side-street-kit@side-street-kit
```

Start a new Claude Code session in the app's repo. Then ask Claude to apply the Side Street kit.

If the app already has an accent and marks here, the plugin is all you need.
For a new app, the skill asks for the path to a clone of this repo, because it adds the app to the kit.

### Apply the kit to an app

Follow `docs/apply-checklist.md`, or use the skill.

### Make the mark for a new app

```sh
uv run scripts/make_marks.py --app "new-app" --accent ochre
```

Record the assignment in three places: the `app` field in `tokens/palette.json`, the table below, and the accent table in `docs/color.md`.
Then commit the changes to this repo.

### Change a color

Edit `tokens/palette.json`. Then rebuild the tokens, the contrast report, the swatches and the marks:

```sh
uv run scripts/build_tokens.py
uv run scripts/make_marks.py
```

Update the hex values in this file and in `docs/color.md` to match.

## The apps today

| App | Accent | Color | Logo |
|---|---|---|---|
| agentsmith | brick | <img src="assets/swatches/brick.svg" alt="Brick swatch" width="120"> | <img src="assets/apps/agentsmith/logo-footer.svg" alt="agentsmith signpost logo" width="120"> |
| spec-finder | slate | <img src="assets/swatches/slate.svg" alt="Slate swatch" width="120"> | <img src="assets/apps/spec-finder/logo-footer.svg" alt="spec-finder signpost logo" width="120"> |
| Fieldwise | walnut | <img src="assets/swatches/walnut.svg" alt="Walnut swatch" width="120"> | <img src="assets/apps/fieldwise/logo-footer.svg" alt="Fieldwise signpost logo" width="120"> |
| map-trace | denim | <img src="assets/swatches/denim.svg" alt="Denim swatch" width="120"> | <img src="assets/apps/map-trace/logo-footer.svg" alt="map-trace signpost logo" width="120"> |

Open accents: ochre, plum and lavender.

## License

The code, docs, color tokens and skill use the [MIT License](LICENSE).

The license does not cover the Side Street name, the logos and marks in `assets/`, or the app names and logos. See [the notice](NOTICE.md).

The fonts keep the [SIL Open Font License](fonts/OFL.txt).
