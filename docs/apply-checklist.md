# Apply the kit: checklist

Use this for a new app or to bring an existing one in.

## 0. Set up the kit

If the app already has an accent in `tokens/palette.json` and marks in `assets/apps/`, skip this step, step 2,
the `make_marks.py` and `build_tokens.py` commands, and step 8. You do not need a clone.

- [ ] Clone `sidestreetdev/side-street-kit`. Do not change the copy that the Claude plugin installs, because an update replaces it.
- [ ] Pull the latest version of the clone, so the open accents are correct.
- [ ] Follow "Set up the tools once" in the kit `README.md`.
- [ ] Run every `uv run` command from the root of the clone.

## 1. Look first (existing apps)

- [ ] List the app's current fonts, colors, mark, buttons and footer.
- [ ] Note what is part of the app's identity and should stay: mark, shapes, status colors.
- [ ] Note where color carries meaning (hazards, errors). Those stay.

## 2. Pick the accent

- [ ] Check `tokens/palette.json` for open accents (no `app` set).
- [ ] Pick the one that fits the app. If none fits, follow the exception rule in `color.md`.
- [ ] Set the `app` field on that accent and run `uv run scripts/build_tokens.py`.
- [ ] Update the app tables in the kit `README.md` and `docs/color.md` to match.

## 3. Tokens

- [ ] Copy `tokens/side-street.css` into the app (or the JSON, for non-CSS apps).
- [ ] Set `data-accent="<accent>"` on `<html>`.
- [ ] Point backgrounds, text, borders and focus rings at the tokens.
- [ ] Replace the old action color with `--ss-accent` / `--ss-on-accent` / `--ss-accent-text`.

## 4. Type

- [ ] Load Overpass and Overpass Mono.
- [ ] Set body, headings and UI to `--ss-font-sans`. Code and number columns to `--ss-font-mono`.
- [ ] Use the size scale in `type.md`.

## 5. Mark and footer

- [ ] Run `uv run scripts/make_marks.py --app "<name>" --accent <accent>`.
- [ ] Add the footer with `logo-footer.svg` and "A Side Street project".
- [ ] If the app has no mark of its own, use the signpost favicon set. Otherwise keep its own.

## 6. Words

- [ ] Sentence case for titles, buttons and menus.
- [ ] Remove hype words and exclamation marks.
- [ ] The first line of the app says what it does.

## 7. Check

- [ ] Run `uv run scripts/build_tokens.py` and confirm every pair passes.
- [ ] Look at the app in light and dark mode.
- [ ] Tab through it: focus rings are visible on both backgrounds.
- [ ] The app's own mark, shapes and status colors are unchanged.

## 8. Save the kit changes

- [ ] In the clone, commit `tokens/`, `docs/`, `README.md` and `assets/`.
- [ ] Push the commit. If you skip this step, another app can take the same accent.
