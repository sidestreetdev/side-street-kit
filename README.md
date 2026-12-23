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

Run every command from the root of this repo.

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

Link the skill into your Claude skills folder:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD/skill/apply-side-street" ~/.claude/skills/apply-side-street
```

Start a new Claude Code session in the app's repo. Then ask Claude to apply the Side Street kit, and give it the path to this repo.

### Apply the kit to an app

Follow `docs/apply-checklist.md`, or use the skill.

### Make the mark for a new app

```sh
uv run scripts/make_marks.py --app "new-app" --accent ochre
```

Record the assignment in three places: the `app` field in `tokens/palette.json`, the table below, and the accent table in `docs/color.md`.
Then commit the changes to this repo.

### Change a color

Edit `tokens/palette.json`. Then rebuild the tokens, the contrast report and the marks:

```sh
uv run scripts/build_tokens.py
uv run scripts/make_marks.py
```

## The apps today

| App | Accent |
|---|---|
| agentsmith | brick |
| spec-finder | slate |
| Fieldwise | walnut |
| map-trace | denim |
| (open) | ochre, plum, lavender |
