#!/usr/bin/env python3
"""Build Side Street tokens and check every contrast pair.

Reads tokens/palette.json. Writes tokens/side-street.css, tokens/side-street.json,
docs/contrast.md and the color swatches in assets/swatches/. Exits non-zero if any required pair is below its target.

Usage: uv run scripts/build_tokens.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_MIN = 4.5      # WCAG AA for normal text
UI_MIN = 3.0        # WCAG AA for focus rings and other UI shapes
TINT_TARGET = 4.6   # small margin above 4.5 when we make a tint


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{round(c):02X}" for c in rgb)


def luminance(h):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def mix(a, b, t):
    """Mix color a toward b by fraction t."""
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def text_tint(color, bg, toward):
    """Return color as is if it reads as text on bg, else the smallest mix toward `toward` that does."""
    if contrast(color, bg) >= TEXT_MIN:
        return color
    for i in range(1, 101):
        c = mix(color, toward, i / 100)
        if contrast(c, bg) >= TINT_TARGET:
            return c
    raise ValueError(f"no tint found for {color}")


def write_swatches(colors, outline):
    """Write one SVG per color. The outline keeps paper and ink visible on a page of the same color."""
    out = ROOT / "assets/swatches"
    out.mkdir(parents=True, exist_ok=True)
    for name, hexv in colors.items():
        (out / f"{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 40" width="120" height="40" '
            f'role="img" aria-label="{name} {hexv}">\n'
            f'<rect x="0.5" y="0.5" width="119" height="39" rx="6" fill="{hexv}" stroke="{outline}"/>\n</svg>\n')


def main():
    pal = json.loads((ROOT / "tokens/palette.json").read_text())
    paper = pal["neutrals"]["paper"]["hex"]
    ink = pal["neutrals"]["ink"]["hex"]
    named = {"paper": paper, "ink": ink}

    colors = {"green": pal["primary"]["green"]}
    colors.update(pal["accents"])

    rows, failures = [], []

    def check(label, fg, bg, need):
        r = contrast(fg, bg)
        ok = r >= need
        rows.append((label, fg, bg, r, need, ok))
        if not ok:
            failures.append(label)

    sage = pal["neutrals"]["sage"]["hex"]
    pole = pal["neutrals"]["pole"]["hex"]
    dark_surface = mix(ink, paper, 0.08)

    derived = {}
    for name, c in colors.items():
        hexv = c["hex"]
        on = named[c["on"]]
        light_text = text_tint(hexv, paper, ink)
        dark_text = text_tint(hexv, ink, paper)
        derived[name] = {
            "fill": hexv,
            "on_fill": on,
            "text_light": light_text,
            "text_dark": dark_text,
        }
        check(f"{name} fill, {c['on']} lettering", on, hexv, TEXT_MIN)
        check(f"{name} as text on paper (raw)", hexv, paper, 0)
        check(f"{name} as text on ink (raw)", hexv, ink, 0)
        check(f"{name} text tint on paper", light_text, paper, TEXT_MIN)
        check(f"{name} text tint on ink", dark_text, ink, TEXT_MIN)
        check(f"{name} focus ring on paper", light_text, paper, UI_MIN)
        check(f"{name} focus ring on ink", dark_text, ink, UI_MIN)
        # No target: the tints are made for paper and ink, and docs/color.md keeps accent text off panels.
        check(f"{name} text tint on sage (avoid)", light_text, sage, 0)
        check(f"{name} text tint on dark surface (avoid)", dark_text, dark_surface, 0)

    check("ink body text on paper", ink, paper, TEXT_MIN)
    check("paper body text on ink", paper, ink, TEXT_MIN)
    check("ink text on sage", ink, sage, TEXT_MIN)
    check("green large text on sage (headings, signs only)", colors["green"]["hex"], sage, UI_MIN)
    check("pole gray on paper (UI line)", pole, paper, UI_MIN)
    check("muted text: pole gray on paper", pole, paper, TEXT_MIN)
    muted_dark = text_tint(pole, ink, paper)
    check("muted text on ink (pole tint)", muted_dark, ink, TEXT_MIN)
    check("paper text on dark surface", paper, dark_surface, TEXT_MIN)
    check("muted text on dark surface (avoid)", muted_dark, dark_surface, 0)
    check("pole gray on sage (muted text)", pole, sage, TEXT_MIN)

    write_swatches({n: c["hex"] for n, c in {**colors, **pal["neutrals"]}.items()}, pole)

    # ---- JSON tokens
    tokens = {
        "font": {
            "sans": "'Overpass', system-ui, -apple-system, 'Segoe UI', sans-serif",
            "mono": "'Overpass Mono', ui-monospace, SFMono-Regular, Menlo, monospace",
        },
        "neutral": {k: v["hex"] for k, v in pal["neutrals"].items()},
        "color": derived,
        "mode": {
            "light": {
                "bg": paper, "surface": sage, "text": ink, "muted": pole,
                "border": pole, "brand": derived["green"]["text_light"],
            },
            "dark": {
                "bg": ink, "surface": dark_surface, "text": paper,
                "muted": muted_dark, "border": muted_dark,
                "brand": derived["green"]["text_dark"],
            },
        },
        "apps": {c["app"]: name for name, c in pal["accents"].items() if c.get("app")},
    }
    (ROOT / "tokens/side-street.json").write_text(json.dumps(tokens, indent=2) + "\n")

    # ---- CSS tokens
    L = []
    L.append("/* Side Street tokens. Generated by scripts/build_tokens.py. Do not edit by hand. */")
    L.append("/* Pick an accent: <html data-accent=\"denim\">. Dark mode follows the system,")
    L.append("   or force it with <html data-theme=\"dark\"> / data-theme=\"light\". */")
    L.append("")
    L.append(":root {")
    L.append(f"  --ss-font-sans: {tokens['font']['sans']};")
    L.append(f"  --ss-font-mono: {tokens['font']['mono']};")
    for k, v in pal["neutrals"].items():
        L.append(f"  --ss-{k}: {v['hex']};")
    for name, d in derived.items():
        L.append(f"  --ss-{name}: {d['fill']};")
        L.append(f"  --ss-{name}-on: {d['on_fill']};")
        L.append(f"  --ss-{name}-text-light: {d['text_light']};")
        L.append(f"  --ss-{name}-text-dark: {d['text_dark']};")
    L.append("}")
    L.append("")

    def mode_block(mode):
        m = tokens["mode"][mode]
        out = [
            f"  --ss-bg: {m['bg']};",
            f"  --ss-surface: {m['surface']};",
            f"  --ss-text: {m['text']};",
            f"  --ss-muted: {m['muted']};",
            f"  --ss-border: {m['border']};",
            f"  --ss-brand: {m['brand']};",
            f"  --ss-accent-text: var(--ss-accent-text-{mode});",
            f"  color-scheme: {mode};",
        ]
        return out

    L.append(":root, [data-theme=\"light\"] {")
    L += mode_block("light")
    L.append("}")
    L.append("@media (prefers-color-scheme: dark) {")
    L.append("  :root:not([data-theme=\"light\"]) {")
    L += ["  " + x for x in mode_block("dark")]
    L.append("  }")
    L.append("}")
    L.append("[data-theme=\"dark\"] {")
    L += mode_block("dark")
    L.append("}")
    L.append("")
    L.append("/* Accent: fill for buttons and blades, on = lettering on the fill,")
    L.append("   accent-text = links, text and focus rings (switches with the mode). */")
    for name in pal["accents"]:
        L.append(f"[data-accent=\"{name}\"] {{")
        L.append(f"  --ss-accent: var(--ss-{name});")
        L.append(f"  --ss-on-accent: var(--ss-{name}-on);")
        L.append(f"  --ss-accent-text-light: var(--ss-{name}-text-light);")
        L.append(f"  --ss-accent-text-dark: var(--ss-{name}-text-dark);")
        L.append("}")
    L.append("")
    (ROOT / "tokens/side-street.css").write_text("\n".join(L))

    # ---- contrast report
    R = ["# Contrast report", "",
         "Generated by `scripts/build_tokens.py`. Ratios use the WCAG 2 formula.",
         "Text needs 4.5:1. Focus rings and UI lines need 3:1. Rows with no target are for reference.", "",
         "| Pair | Foreground | Background | Ratio | Target | Result |",
         "|---|---|---|---|---|---|"]
    for label, fg, bg, r, need, ok in rows:
        res = "pass" if ok and need else ("reference" if not need else "FAIL")
        R.append(f"| {label} | `{fg}` | `{bg}` | {r:.2f} | {need or '-'} | {res} |")
    (ROOT / "docs/contrast.md").write_text("\n".join(R) + "\n")

    for name, d in derived.items():
        print(f"{name:9} fill {d['fill']} on {d['on_fill']}  text-light {d['text_light']}  text-dark {d['text_dark']}")
    print("muted on ink:", muted_dark)
    if failures:
        print("FAILED:", *failures, sep="\n  ")
        sys.exit(1)
    print(f"All {sum(1 for r in rows if r[4])} required pairs pass.")


if __name__ == "__main__":
    main()
