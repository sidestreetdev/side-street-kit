# Apply the kit: checklist

Use this for a new app or to bring an existing one in.

## 1. Look first (existing apps)

- [ ] List the app's current fonts, colors, mark, buttons and footer.
- [ ] Note what is part of the app's identity and should stay: mark, shapes, status colors.
- [ ] Note where color carries meaning (hazards, errors). Those stay.

## 2. Pick the accent

- [ ] Check `tokens/palette.json` for open accents (no `app` set).
- [ ] Pick the one that fits the app. If none fits, follow the exception rule in `color.md`.
- [ ] Set the `app` field on that accent and run `python3 scripts/build_tokens.py`.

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

- [ ] Run `python3 scripts/make_marks.py --app "<name>" --accent <accent>`.
- [ ] Add the footer with `logo-footer.svg` and "A Side Street project".
- [ ] If the app has no mark of its own, use the signpost favicon set. Otherwise keep its own.

## 6. Words

- [ ] Sentence case for titles, buttons and menus.
- [ ] Remove hype words and exclamation marks.
- [ ] The first line of the app says what it does.

## 7. Check

- [ ] Run `python3 scripts/build_tokens.py` and confirm every pair passes.
- [ ] Look at the app in light and dark mode.
- [ ] Tab through it: focus rings are visible on both backgrounds.
- [ ] The app's own mark, shapes and status colors are unchanged.
