---
name: apply-side-street
description: Apply the Side Street brand kit (Dillon's shared look for his hobby apps and side projects) to a new or existing app. Use when asked to add an app to Side Street, apply or align the brand kit, give an app its signpost logo or favicon, pick an app accent color, or add the "A Side Street project" footer.
---

# Apply the Side Street kit

Side Street is a shared base, not a full redesign. The app gets Side Street's type, backgrounds,
accent action color, footer and voice. It keeps its own mark, layout, shapes and status colors.

## Find the kit

Read the kit from `${CLAUDE_PLUGIN_ROOT}`. It holds `README.md`, `docs/`, `tokens/`, `assets/`, `fonts/` and `scripts/`.
If that path is not a real folder, use the folder two levels above this file.
Paths below that start with `docs/`, `tokens/`, `assets/` or `fonts/` are in the kit, not in the app.

Never write to the installed copy. An update replaces that folder, so the changes would be lost.

Read `docs/app-recipe.md` and `docs/color.md` before changing anything.

## Decide if you need a clone

Look for the app in `tokens/palette.json` (the `app` fields) and in `assets/apps/`.

- **The app has an accent and marks:** you need no clone. Use them, and skip the parts of the steps marked "clone only".
- **The app is missing either one:** you need a clone of `sidestreetdev/side-street-kit`, because the kit itself must change.

To get the clone ready:

1. Ask the user for the path to their clone, or offer to clone the repo to a folder they choose.
2. Check for write access: `gh repo view sidestreetdev/side-street-kit --json viewerPermission`.
   `WRITE`, `MAINTAIN` and `ADMIN` have it. If `gh` is not available, ask the user.
3. **No write access:** tell the user that the accent set and the marks belong to Side Street, so you cannot add their
   app to the kit. They can fork the kit and set their own name, colors and marks. `NOTICE.md` says what the license covers.
   Stop here, unless they give you the path to their fork. Then use the fork as the clone.
4. Pull the latest version of the clone and look for the app again. The installed copy can be out of date.
   If the app is there now, use its accent and marks from the clone.
5. Follow "Set up the tools once" in the clone's `README.md`.

From then on, read the kit from the clone. Run every `uv run` command from the root of the clone.

## Steps

1. **Look at the app first.** For an existing app, list its fonts, colors, mark, button shapes,
   status colors and footer. Note what is the app's own identity. Do not change those.

2. **Pick the accent (clone only).** If the app already has an accent, use it and go to step 3.
   Otherwise open `tokens/palette.json` in the clone. Accents with no `app` value are open.
   - Suggest the open accent that best fits the app's subject or mood, with one line on why.
   - Never use street-sign green `#4F6F5A`. It belongs to Side Street.
   - Go outside the set only if all seven are taken or none fits. An exception must be muted,
     clearly different from green and the set, and reach 4.5:1 with paper or ink lettering.
   - Ask the owner to confirm the accent before writing it anywhere.
   - Record it: set the accent's `app` field, then run `uv run scripts/build_tokens.py`.
   - Update the app tables in the clone's `README.md` and `docs/color.md` to match.

3. **Set the tokens.** Copy `tokens/side-street.css` into the app (or use `side-street.json`).
   Set `data-accent="<accent>"` on `<html>`. Map:
   - page background and text to `--ss-bg` and `--ss-text`,
   - panels to `--ss-surface`, with `--ss-text` for all text on them,
   - muted text and borders to `--ss-muted` and `--ss-border`,
   - primary buttons and selected states to `--ss-accent` with `--ss-on-accent` lettering,
   - links, accent text and focus rings to `--ss-accent-text`.
   Put links, accent text and muted text on `--ss-bg`, not on `--ss-surface`, where most are below 4.5:1.
   Support light and dark mode. Never use a fill hex as text color; use the text tokens.

4. **Swap the fonts.** Load Overpass and Overpass Mono (Google Fonts or `fonts/`).
   If the app uses middle dots (`·`), self-host with the snippet in `docs/type.md`,
   because the dot has no width in Overpass.
   Body, headings and UI use `--ss-font-sans`. Code, IDs and number columns use `--ss-font-mono`.
   An app's own logo may keep its display face.

5. **Make the mark (clone only).** If `assets/apps/<slug>/` already exists, use it and go to step 6.
   Otherwise run `uv run scripts/make_marks.py --app "<App name>" --accent <accent>`.
   This writes `assets/apps/<slug>/` with logos, a footer mark and favicons.
   Render check: open the PNGs and confirm both blades and the lettering are visible.

6. **Add the footer.** Copy `assets/apps/<slug>/logo-footer.svg` into the app and add the footer from
   `docs/app-recipe.md`: the signpost at 80px tall and the line "A Side Street project".

7. **Favicon.** If the app has its own icon, keep it. If not, use the signpost favicon set
   (`favicon-light.svg`, `favicon-dark.svg` with a `prefers-color-scheme` media query, the 180px
   PNG as the Apple touch icon, the `.ico` as a fallback).

8. **Fix the words.** Sentence case for titles, buttons and menus. No hype words, no exclamation
   marks. The first line says what the app does. See `docs/core-and-voice.md`.

9. **Check.**
   - Clone only: `uv run scripts/build_tokens.py` passes every pair.
   - View the app in light and dark mode. Tab through it and confirm focus rings show on both.
   - Any new color pair you introduced reaches 4.5:1 for text, 3:1 for UI shapes.
   - The app's own mark, shapes and status colors are unchanged.

10. **Save the kit changes (clone only).** Commit `tokens/`, `docs/`, `README.md` and `assets/` in the clone.
    Ask the owner before you push. Tell them that another app can take the same accent until the commit is pushed.

## Report

Tell the owner which accent the app got, what changed (fonts, colors, footer, copy),
what you kept, and any color pair that needed a decision. Do not push, deploy or open a pull
request unless the owner asks.
