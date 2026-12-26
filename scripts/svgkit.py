"""A very small SVG writer for the schematic figures.

Coordinates are in tenths of a millimetre, so a figure of 183 mm is 1830 units wide.
Every panel and every lattice is a named group, and all lettering stays text, so the
files can be edited in Inkscape, Illustrator, Affinity Designer or PowerPoint.
"""
import html
import math

import numpy as np

PT = 3.5278                                   # one point in tenths of a millimetre
FONT = "Arial, Helvetica, 'Liberation Sans', sans-serif"
INK, SOFT, FAINT, PAPER = "#1F2933", "#5F6B7A", "#C9D1DA", "#FFFFFF"
BLUE, ORANGE, GREEN, PINK = "#0072B2", "#D55E00", "#00795A", "#A8467F"
TINT = {BLUE: "#E6F0F8", ORANGE: "#FBEBDD", GREEN: "#E3F2EC", PINK: "#F6E8F0", INK: "#EEF1F4"}


class Canvas:
    def __init__(self, width_mm, height_mm, title):
        self.w, self.h = width_mm * 10, height_mm * 10
        self.out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_mm}mm" height="{height_mm}mm" '
            f'viewBox="0 0 {self.w:g} {self.h:g}" font-family="{FONT}" fill="{INK}">',
            f"<title>{html.escape(title)}</title>",
            f'<rect id="background" width="{self.w:g}" height="{self.h:g}" fill="{PAPER}"/>']

    def open(self, name):
        self.out.append(f'<g id="{name}">')

    def close(self):
        self.out.append("</g>")

    def text(self, x, y, s, pt=7, bold=False, italic=False, anchor="start", color=INK, mono=False, halo=False):
        if halo:                              # the same word in white with a thick edge, underneath
            self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{pt * PT:.1f}" text-anchor="{anchor}" fill="{PAPER}" '
                            f'stroke="{PAPER}" stroke-width="7" stroke-linejoin="round">{html.escape(s)}</text>')
        extra = (' font-weight="bold"' if bold else "") + (' font-style="italic"' if italic else "")
        if mono:
            extra += " font-family=\"'Courier New', 'Liberation Mono', monospace\""
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{pt * PT:.1f}" text-anchor="{anchor}" '
                        f'fill="{color}"{extra}>{s if "<tspan" in s else html.escape(s)}</text>')

    def lines(self, x, y, rows, pt=7, step=1.3, **kw):
        for k, s in enumerate(rows):
            self.text(x, y + k * pt * PT * step, s, pt, **kw)

    def line(self, x1, y1, x2, y2, color=INK, width=2.5, dash="", cap="round"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
                        f'stroke-width="{width:.1f}" stroke-linecap="{cap}"{d}/>')

    def rect(self, x, y, w, h, fill="none", stroke="none", width=2, r=10):
        self.out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" '
                        f'stroke="{stroke}" stroke-width="{width}"/>')

    def circle(self, x, y, r, fill=INK, stroke="none", width=2):
        self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def path(self, d, fill="none", stroke=INK, width=2.5, dash=""):
        e = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" '
                        f'stroke-linejoin="round"{e}/>')

    def arrow(self, x1, y1, x2, y2, color=INK, width=3, head=16):
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        self.line(x1, y1, bx, by, color, width, cap="butt")
        px, py = -math.sin(a) * head * 0.42, math.cos(a) * head * 0.42
        self.path(f"M{x2:.1f} {y2:.1f} L{bx + px:.1f} {by + py:.1f} L{bx - px:.1f} {by - py:.1f} Z", color, color, 1)

    def letter(self, x, y, s):
        self.text(x, y, s, 9, bold=True)

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.out + ["</svg>", ""]))


class View:
    """Parallel projection of a cube of edge N, centred on (cx, cy), `size` units wide."""

    def __init__(self, cx, cy, size, N=4, turn=24, tilt=17):
        t, e = math.radians(turn), math.radians(tilt)
        self.right = np.array([math.cos(t), math.sin(t), 0.0])
        self.away = np.array([-math.sin(t) * math.cos(e), math.cos(t) * math.cos(e), -math.sin(e)])
        self.up = np.cross(self.right, self.away)
        self.up *= np.sign(self.up[2])
        self.c, self.N = np.full(3, N / 2), N
        self.k = size / (N * (abs(self.right[0]) + abs(self.right[1])))
        self.cx, self.cy = cx, cy

    def __call__(self, p):
        q = np.asarray(p, float) - self.c
        return self.cx + self.k * (q @ self.right), self.cy - self.k * (q @ self.up)

    def depth(self, p):
        """0 at the front corner of the cube, 1 at the back corner."""
        q = (np.asarray(p, float) - self.c) @ self.away
        m = self.N / 2 * np.abs(self.away).sum()
        return float((q + m) / (2 * m))


def mix(a, b, t):
    """Blend two hex colours."""
    x, y = (np.array([int(c[k:k + 2], 16) for k in (1, 3, 5)]) for c in (a, b))
    return "#" + "".join(f"{int(round(v)):02X}" for v in x + (y - x) * t)


def cube(cv, view, color=FAINT, width=1.8):
    N = view.N
    corners = [(x, y, z) for x in (0, N) for y in (0, N) for z in (0, N)]
    for a in corners:
        for k in range(3):
            if a[k] == 0:
                b = list(a)
                b[k] = N
                cv.line(*view(a), *view(b), color, width, dash="7 6")


def lattice(cv, view, segments, color=INK, width=9, node=10, colors=None, node_colors=None, skip_nodes=False):
    """Draw struts from back to front; a white rim shows which strut passes in front."""
    order = sorted(range(len(segments)),
                   key=lambda k: -(view.depth(segments[k][0]) + view.depth(segments[k][1])))
    for k in order:
        a, b = segments[k]
        c = colors[k] if colors else color
        t = 0.5 * (view.depth(a) + view.depth(b))
        w = width * (1.12 - 0.34 * t)
        shade = mix(c, "#FFFFFF", 0.52 * t)
        cv.line(*view(a), *view(b), PAPER, w + 5)
        cv.line(*view(a), *view(b), shade, w)
    if skip_nodes:
        return
    pts = sorted({p for s in segments for p in s}, key=lambda p: -view.depth(p))
    for p in pts:
        c = (node_colors or {}).get(p, color)
        t = view.depth(p)
        cv.circle(*view(p), node * (1.1 - 0.3 * t), mix(c, "#FFFFFF", 0.45 * t), PAPER, 2)
