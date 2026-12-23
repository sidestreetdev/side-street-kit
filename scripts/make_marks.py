#!/usr/bin/env python3
"""Draw Side Street signpost marks, favicons and the ss monogram.

Everything is drawn as plain polygons in absolute coordinates: no transforms,
no <use>, no clipPath, no gradients, no live text. The lettering is real
Overpass ExtraBold outlines, projected through the same perspective camera
as the blades, so it sits on the sign faces correctly.

Usage:
  uv run scripts/make_marks.py                  # Side Street + every assigned app
  uv run scripts/make_marks.py --app "new-app" --accent ochre
  uv run scripts/make_marks.py --no-png         # SVG only

Needs: run `uv sync` once. PNG and ICO output also needs the cairo library (see README.md).
"""
import argparse
import io
import json
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
PAL = json.loads((ROOT / "tokens/palette.json").read_text())
PAPER = PAL["neutrals"]["paper"]["hex"]
INK = PAL["neutrals"]["ink"]["hex"]
POLE = PAL["neutrals"]["pole"]["hex"]
SAGE = PAL["neutrals"]["sage"]["hex"]
GREEN = PAL["primary"]["green"]["hex"]
LETTER = {"paper": PAPER, "ink": INK}

# ---------------------------------------------------------------- geometry
L = 1.20        # half length of a blade
H = 0.32        # blade height
T = 0.022       # blade thickness
GAP = 0.15      # space between the blades (connector)
R_POLE = 0.046
BORDER_IN = 0.055   # inner border line inset
BORDER_W = 0.011
RIVET_IN = 0.030
RIVET_R = 0.0125

Y_LOW = 0.0                 # lower blade bottom
Y_UP = H + GAP              # upper blade bottom


class geometry:
    """Temporarily change blade proportions, e.g. chunkier blades for favicons."""

    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        g = globals()
        self.old = {k: g[k] for k in ("L", "H", "GAP", "Y_UP")}
        g.update(self.kw)
        g["Y_UP"] = g["H"] + g["GAP"]

    def __exit__(self, *exc):
        globals().update(self.old)


# ---------------------------------------------------------------- color helpers
def _rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)


def mix(a, b, t):
    return _hex([x + (y - x) * t for x, y in zip(_rgb(a), _rgb(b))])


def shade(c, k):
    """k < 0 darkens toward black, k > 0 lightens toward white."""
    return mix(c, "#000000", -k) if k < 0 else mix(c, "#FFFFFF", k)


# ---------------------------------------------------------------- vectors
def sub(a, b): return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
def add(a, b): return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]
def mul(a, s): return [a[0] * s, a[1] * s, a[2] * s]
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    n = math.sqrt(dot(a, a))
    return [a[0] / n, a[1] / n, a[2] / n]


LIGHT = norm([-0.35, 0.55, 0.75])


class Camera:
    """Perspective camera. az is degrees from +x toward +z; 45 is the true corner view."""

    def __init__(self, az=47.0, dist=8.0, eye_y=-0.45, target=(0, 0.42, 0), f=1250):
        a = math.radians(az)
        self.pos = [dist * math.cos(a), eye_y, dist * math.sin(a)]
        self.fwd = norm(sub(list(target), self.pos))
        self.right = norm(cross(self.fwd, [0, 1, 0]))
        self.up = cross(self.right, self.fwd)
        self.f = f

    def p(self, w):
        d = sub(w, self.pos)
        z = dot(d, self.fwd)
        return (self.f * dot(d, self.right) / z, -self.f * dot(d, self.up) / z)

    def faces(self, point, normal):
        return dot(sub(self.pos, point), normal) > 0


# ---------------------------------------------------------------- font outlines
class FlatPen(BasePen):
    """Collects glyph contours as flattened point lists."""

    def __init__(self, glyphset, steps=8):
        super().__init__(glyphset)
        self.contours, self.cur, self.steps = [], [], steps

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps
            self.cur.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
            self.cur.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))

    def _closePath(self):
        if self.cur:
            self.contours.append(self.cur)
        self.cur = []

    _endPath = _closePath


class Font:
    def __init__(self, path, wght):
        tt = instantiateVariableFont(TTFont(path), {"wght": wght})
        self.gs = tt.getGlyphSet()
        self.cmap = tt.getBestCmap()
        self.upm = tt["head"].unitsPerEm
        self.cap = tt["OS/2"].sCapHeight
        self.xh = tt["OS/2"].sxHeight

    def outline(self, text, tracking=0.0):
        """Return (contours in font units, total advance) for a line of text."""
        x, out = 0.0, []
        for ch in text:
            g = self.cmap.get(ord(ch))
            if g is None:
                continue
            pen = FlatPen(self.gs)
            self.gs[g].draw(pen)
            out += [[(px + x, py) for px, py in c] for c in pen.contours]
            x += self.gs[g].width + tracking * self.upm
        return out, x - tracking * self.upm


FONT = None


def font():
    global FONT
    if FONT is None:
        FONT = Font(ROOT / "fonts/Overpass[wght].ttf", 800)
    return FONT


# ---------------------------------------------------------------- svg helpers
def poly(pts, fill, extra=""):
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def path(contours, fill):
    d = " ".join("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in c) + " Z" for c in contours)
    return f'<path d="{d}" fill="{fill}" fill-rule="nonzero"/>'


class Scene:
    def __init__(self, cam):
        self.cam, self.items, self.pts = cam, [], []

    def add(self, svg, pts2d):
        self.items.append(svg)
        self.pts += pts2d

    # solid of revolution around the y axis, e.g. pole, cap, connector
    def lathe(self, rings, color, keep=None, n=40):
        cam = self.cam
        for j in range(len(rings) - 1):
            (y0, r0), (y1, r1) = rings[j], rings[j + 1]
            for k in range(n):
                a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
                q = [[r0 * math.cos(a0), y0, r0 * math.sin(a0)],
                     [r0 * math.cos(a1), y0, r0 * math.sin(a1)],
                     [r1 * math.cos(a1), y1, r1 * math.sin(a1)],
                     [r1 * math.cos(a0), y1, r1 * math.sin(a0)]]
                am = (a0 + a1) / 2
                slope = (r0 - r1) / (y1 - y0) if y1 != y0 else 0
                nrm = norm([math.cos(am), slope, math.sin(am)]) if y1 != y0 else [0, -1 if r1 > r0 else 1, 0]
                if y1 == y0:
                    nrm = [0, 1 if r0 > r1 else -1, 0]
                mid = mul(add(add(q[0], q[1]), add(q[2], q[3])), 0.25)
                if not cam.faces(mid, nrm):
                    continue
                if keep and not keep(mid):
                    continue
                lit = max(0.0, dot(nrm, LIGHT))
                c = shade(color, -0.42 + 0.62 * lit)
                p2 = [cam.p(v) for v in q]
                self.add(poly(p2, c, f' stroke="{c}" stroke-width="0.6" stroke-linejoin="round"'), p2)

    def quad(self, world, fill):
        p2 = [self.cam.p(v) for v in world]
        self.add(poly(p2, fill), p2)


# ---------------------------------------------------------------- the blades
def blade(scene, axis, y0, face, letter, text, details=True):
    """axis 'x' = blade along x, readable face at z=+T/2. axis 'z' = along z, face at x=+T/2."""
    cam = scene.cam

    def W(u, v, d=T / 2):
        # u along the reading direction, v up from blade bottom, d out of the face
        if axis == "x":
            return [u, y0 + v, d]
        return [d, y0 + v, -u]

    # underside (seen from below) and the near end
    under = [W(-L, 0, T / 2), W(L, 0, T / 2), W(L, 0, -T / 2), W(-L, 0, -T / 2)]
    scene.quad(under, shade(face, -0.38))
    near_u = L if axis == "x" else -L        # end nearest the camera
    end = [W(near_u, 0, T / 2), W(near_u, H, T / 2), W(near_u, H, -T / 2), W(near_u, 0, -T / 2)]
    scene.quad(end, shade(face, -0.22))
    # face
    scene.quad([W(-L, 0), W(L, 0), W(L, H), W(-L, H)], face)

    if details:
        # inner border as a ring: outer rectangle plus inner rectangle, even-odd
        o, i = BORDER_IN, BORDER_IN + BORDER_W
        outer = [cam.p(W(u, v)) for u, v in [(-L + o, o), (L - o, o), (L - o, H - o), (-L + o, H - o)]]
        inner = [cam.p(W(u, v)) for u, v in [(-L + i, i), (-L + i, H - i), (L - i, H - i), (L - i, i)]]
        d = ("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in outer) + " Z M"
             + " L".join(f"{x:.2f},{y:.2f}" for x, y in inner) + " Z")
        scene.add(f'<path d="{d}" fill="{letter}" fill-rule="evenodd"/>', outer)
        # corner rivets
        for cu in (-L + RIVET_IN, L - RIVET_IN):
            for cv in (RIVET_IN, H - RIVET_IN):
                ring = [cam.p(W(cu + RIVET_R * math.cos(a), cv + RIVET_R * math.sin(a), T / 2 + 0.002))
                        for a in [2 * math.pi * k / 16 for k in range(16)]]
                scene.add(poly(ring, shade(face, -0.45)), ring)
                dot2 = [cam.p(W(cu - 0.003 + RIVET_R * 0.45 * math.cos(a), cv + 0.003 + RIVET_R * 0.45 * math.sin(a), T / 2 + 0.003))
                        for a in [2 * math.pi * k / 12 for k in range(12)]]
                scene.add(poly(dot2, shade(face, 0.25)), dot2)

    if text:
        f = font()
        contours, adv = f.outline(text.upper(), tracking=0.06)
        cap = H * 0.40
        s = cap / f.cap
        max_w = 2 * L - 2 * (BORDER_IN + 0.09)
        sx = s
        if adv * sx > max_w:                      # long names: condense a little, then shrink
            sx = max(s * 0.86, max_w / adv)
            if adv * sx > max_w:
                s *= max_w / (adv * sx)
                sx = max_w / adv
        w = adv * sx
        base = (H - f.cap * s) / 2
        proj = [[cam.p(W(-w / 2 + px * sx, base + py * s, T / 2 + 0.001)) for px, py in c] for c in contours]
        scene.add(path(proj, letter), [p for c in proj for p in c])


# ---------------------------------------------------------------- the signpost
def signpost(cam, low_face, low_letter, low_text, top_text="SIDE STREET", details=True, pole_drop=1.15):
    sc = Scene(cam)
    # pole and bulky round cap that grips under the lower blade
    cap_r = 0.078
    sc.lathe([(-pole_drop - 2, R_POLE), (-0.30, R_POLE)], POLE)
    sc.lathe([(-0.30, R_POLE), (-0.27, 0.060), (-0.24, cap_r), (-0.05, cap_r), (-0.03, cap_r + 0.008),
              (-0.01, cap_r + 0.008), (0.0, 0.066)], POLE)
    lip = [(0.0, 0.066), (0.045, 0.066), (0.055, 0.050)]
    sc.lathe(lip, POLE, keep=lambda m: m[0] < 0)                 # behind the lower blade
    # lower collar of the connector, back half
    low_collar = [(H - 0.035, 0.058), (H + 0.020, 0.058), (H + 0.028, 0.048)]
    sc.lathe(low_collar, POLE, keep=lambda m: m[0] < 0)

    # slim pole-width connector between the blades
    sc.lathe([(H + 0.028, 0.040), (Y_UP - 0.028, 0.040)], POLE)
    up_collar = [(Y_UP - 0.028, 0.048), (Y_UP - 0.020, 0.058), (Y_UP + 0.035, 0.058)]
    sc.lathe(up_collar, POLE, keep=lambda m: m[2] < 0)

    # The upper blade goes first: where the two overlap on screen, it is always
    # the far half of the upper blade behind the near half of the lower blade.
    blade(sc, "x", Y_UP, GREEN, PAPER, top_text, details)
    sc.lathe(up_collar, POLE, keep=lambda m: m[2] >= 0)

    blade(sc, "z", Y_LOW, low_face, low_letter, low_text, details)
    sc.lathe(lip, POLE, keep=lambda m: m[0] >= 0)                # in front of the lower blade
    sc.lathe(low_collar, POLE, keep=lambda m: m[0] >= 0)
    return sc


def frame(sc, pad, bottom_y=None, square=False):
    xs = [p[0] for p in sc.pts]
    ys = [p[1] for p in sc.pts]
    x0, x1 = min(xs) - pad, max(xs) + pad
    y0 = min(ys) - pad
    y1 = bottom_y if bottom_y is not None else max(ys) + pad
    if square:
        w, h = x1 - x0, y1 - y0
        if w > h:
            y0 -= (w - h) / 2
            y1 += (w - h) / 2
        else:
            x0 -= (h - w) / 2
            x1 += (h - w) / 2
    return x0, y0, x1 - x0, y1 - y0


def svg_doc(box, body, bg=None, title="", rx=0):
    x, y, w, h = box
    title = escape(title, {'"': "&quot;"})
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {w:.2f} {h:.2f}" '
           f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">',
           f"<title>{title}</title>"]
    if bg:
        out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx:.2f}" fill="{bg}"/>')
    out += body
    out.append("</svg>")
    return "\n".join(out) + "\n"


def logo(low_face, low_letter, low_text, title):
    cam = Camera()
    sc = signpost(cam, low_face, low_letter, low_text)
    # crop the pole at a fixed point below the cap so every logo has the same height
    bottom = cam.p([0, -0.95, 0])[1]
    box = frame(sc, pad=40, bottom_y=bottom)
    out = {mode: svg_doc(box, sc.items, bg, title) for mode, bg in
           (("light", PAPER), ("dark", INK), ("clear", None))}
    # footer: tight crop just under the pole cap, clear background
    out["footer"] = svg_doc(frame(sc, pad=12, bottom_y=cam.p([0, -0.36, 0])[1]), sc.items, None, title)
    return out


def favicon(low_face, title):
    """Lettering-free signpost on a rounded tile, with chunkier blades so it reads at 16 to 32 px."""
    with geometry(L=1.0, H=0.46, GAP=0.10):
        cam = Camera(az=47, dist=8.0, eye_y=-0.6, target=(0, 0.5, 0))
        sc = signpost(cam, low_face, None, None, top_text=None, details=False)
        ends = [cam.p(v) for v in ([-L, Y_UP + H, T], [L, Y_UP + H, T], [T, 0, L], [T, 0, -L],
                                   [T, H, L], [L, Y_UP, T])]
    xs = [p[0] for p in ends]
    ys = [p[1] for p in ends]
    side = (max(xs) - min(xs)) * 1.22
    cx = (max(xs) + min(xs)) / 2
    top = min(ys) - side * 0.12
    box = (cx - side / 2, top, side, side)
    return {mode: svg_doc(box, sc.items, bg, title, rx=side * 0.22) for mode, bg in
            (("light", PAPER), ("dark", INK))}


MONO_FONT = None


def monogram(tile, fg, second, title):
    """Soft lowercase ss: two medium-weight s shapes, the second tucked behind
    and dropped a little, so it reads as a linked pair and never as a bold SS."""
    global MONO_FONT
    if MONO_FONT is None:
        MONO_FONT = Font(ROOT / "fonts/Overpass[wght].ttf", 560)
    f = MONO_FONT
    c1, adv = f.outline("s")
    size = 1000
    s = size * 0.50 / f.xh
    over = adv * 0.42
    drop = f.xh * 0.16
    total = (2 * adv - over) * s
    ox = (size - total) / 2
    oy = size / 2 + (f.xh + drop) * s / 2
    def place(cs, dx, dy):
        return [[(ox + (px + dx) * s, oy - (py - dy) * s) for px, py in c] for c in cs]
    body = [path(place(c1, adv - over, drop), second), path(place(c1, 0, 0), fg)]
    return svg_doc((0, 0, size, size), body, tile, title, rx=size * 0.22)


# ---------------------------------------------------------------- output
def write(svg_text, out_svg, png_widths=(), ico=False):
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text(svg_text)
    if not png_widths and not ico:
        return
    import cairosvg
    from PIL import Image
    for wpx in png_widths:
        suffix = "" if len(png_widths) == 1 else f"-{wpx}"
        cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(out_svg.with_name(out_svg.stem + suffix + ".png")),
                         output_width=wpx)
    if ico:
        png = cairosvg.svg2png(bytestring=svg_text.encode(), output_width=256)
        Image.open(io.BytesIO(png)).save(out_svg.with_suffix(".ico"), sizes=[(16, 16), (32, 32), (48, 48)])


def slugify(name):
    """Folder name for an app. Used for --app and full rebuilds, so both write to one folder."""
    slug = re.sub(r"[\W_]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError(f"no letters or digits in app name {name!r}")
    return slug


def build_app(slug, label, accent, out, png=True):
    a = PAL["accents"][accent]
    face, letter = a["hex"], LETTER[a["on"]]
    d = out / slug
    for mode, svg in logo(face, letter, label, f"{label}, a Side Street project").items():
        write(svg, d / f"logo-{mode}.svg", (1200,) if png else ())
    for mode, svg in favicon(face, label).items():
        write(svg, d / f"favicon-{mode}.svg", (32, 180, 512) if png else (), ico=png and mode == "light")


def build_side_street(out, png=True):
    d = out / "side-street"
    for mode, svg in logo(SAGE, GREEN, "PROJECTS", "Side Street").items():
        write(svg, d / f"logo-{mode}.svg", (1200,) if png else ())
    for mode, svg in favicon(SAGE, "Side Street").items():
        write(svg, d / f"favicon-{mode}.svg", (32, 180, 512) if png else (), ico=png and mode == "light")
    write(monogram(GREEN, PAPER, SAGE, "Side Street"), d / "monogram.svg", (32, 180, 512) if png else ())
    write(monogram(INK, PAPER, mix(GREEN, PAPER, 0.35), "Side Street"), d / "monogram-dark.svg",
          (32, 180, 512) if png else ())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--app", help="app name as it should read on the blade")
    ap.add_argument("--accent", choices=list(PAL["accents"]), help="accent from the fixed set")
    ap.add_argument("--slug", help="folder name (defaults to the app name in lowercase, with hyphens)")
    ap.add_argument("--out", default=str(ROOT / "assets"), help="output folder")
    ap.add_argument("--no-png", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    png = not args.no_png

    if args.app:
        if not args.accent:
            ap.error("--accent is required with --app")
        build_app(args.slug or slugify(args.app), args.app, args.accent, out / "apps", png)
        return

    build_side_street(out, png)
    for accent, a in PAL["accents"].items():
        if a.get("app"):
            build_app(slugify(a["app"]), a["app"], accent, out / "apps", png)
    print("Wrote marks to", out)


if __name__ == "__main__":
    main()
