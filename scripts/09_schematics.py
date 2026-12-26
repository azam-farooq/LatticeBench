"""Step 9. The schematic figures, written as editable SVG files.

Usage:  python scripts/09_schematics.py
Output: figures/svg/fig1_overview.svg, figures/svg/fig2_traps.svg, figures/svg/figS1_gallery.svg
        and the same three as PDF files in figures/pdf, if the program rsvg-convert is installed

Every number that appears in the drawings is computed here by the same code as the
answer key, so the figures cannot drift away from the benchmark.
"""
import json
import pathlib
import shutil
import subprocess
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import svgkit as sv                                                    # noqa: E402
from latticebench.describe import Case, describe_case                  # noqa: E402
from latticebench.exact import networks                                # noqa: E402
from latticebench.lattice import Lattice, degrees, textbook            # noqa: E402
from latticebench.questions import properties                          # noqa: E402
from latticebench.suite import impostors                               # noqa: E402
from svgkit import BLUE, FAINT, GREEN, INK, ORANGE, PAPER, PINK, SOFT, TINT, View  # noqa: E402

OUT = ROOT / "figures" / "svg"


def tick(cv, x, y, ok):
    """A drawn check mark or cross, so that no special font is needed."""
    if ok:
        cv.path(f"M{x:.1f} {y - 9:.1f} l7 8 l13 -18", stroke=GREEN, width=4)
    else:
        cv.path(f"M{x:.1f} {y - 16:.1f} l16 16 M{x + 16:.1f} {y - 16:.1f} l-16 16", stroke=ORANGE, width=4)


def segments(lat):
    return [(a, b) for a, b, _ in lat.box_segments()]


def fig_traps(core):
    t, fake = textbook(), impostors()
    cv = sv.Canvas(183, 83, "Five lattices on which common shortcuts fail")
    sc, bcc, fcc, octm = t["simple cubic"], t["body-centred cubic"], t["face-centred cubic"], fake["octet truss"]
    # a cube frame and a second one moved by half a cell, which shows as a cross
    two = Lattice.make(sc.struts + sc.transform(np.eye(3, dtype=int), (2, 2, 2)).struts)
    cross = [((2, 2, 2), tuple(2 + 2 * s * (k == i) for i in range(3))) for k in range(3) for s in (1, -1)]
    assert networks(two) == 2
    P = {k: properties(v) for k, v in dict(sc=sc, bcc=bcc, fcc=fcc, octm=octm).items()}
    drawn = lambda p: p["b_drawn"] - 3 * p["j_drawn"] + 6
    sign = lambda v: f"+{v}" if v > 0 else f"\u2212{abs(v)}" if v < 0 else "0"
    corner = degrees(sc)[(0, 0, 0)]
    seen = sum((0, 0, 0) in s for s in segments(sc))
    columns = [
        ("a", "Simple cubic", segments(sc), None,
         [f"{P['sc']['j_drawn']} points, {P['sc']['b_drawn']} struts drawn;",
          f"{P['sc']['j']} node, {P['sc']['b']} struts distinct"],
         f"corner joins {seen} struts", f"it joins {corner}", "Literal reading"),
        ("b", "Body-centered cubic", segments(bcc), None,
         [f"b \u2212 3j + 3 = {sign(P['bcc']['maxwell'])},", f"{P['bcc']['z_max']} struts per node"],
         "enough struts, rigid", f"yields to {('no', 'one', 'two')[P['bcc']['soft_strains']]} strains", "Counting rule, whole lattice"),
        ("c", "Face-centered cubic", segments(fcc), None,
         [f"b \u2212 3j + 6 = {sign(drawn(P['fcc']))}", "for the drawn cell"],
         "too few struts, floppy", "straight lines carry load", "Counting rule, drawn cell"),
        ("d", "Thinned octet truss", segments(octm), None,
         [f"b \u2212 3j + 3 = {sign(P['octm']['maxwell'])},", f"{P['octm']['z_max']} struts per node"],
         "an octet truss stretches", f"yields to {('no', 'one', 'two')[P['octm']['soft_strains']]} strain", "Name or resemblance"),
        ("e", "Interlaced networks", segments(sc) + cross, [0] * 12 + [1] * 6,
         [f"{len(two.struts)} struts, {len(two.nodes)} nodes,", "colored by network"],
         "one connected lattice", "two that never touch", "Default assumption"),
    ]
    w = 1830 / 5
    for k, (letter, title, seg, col, facts, says, truth, rule) in enumerate(columns):
        x = k * w + 14
        cv.open(f"panel-{letter}")
        cv.letter(x, 38, letter)
        cv.text(x + 30, 38, title, 7.5, bold=True)
        view = View(x + w / 2 - 14, 238, 262)
        cv.open(f"lattice-{letter}")
        sv.cube(cv, view)
        colors = [(BLUE, ORANGE)[c] for c in col] if col else None
        if letter == "a":
            inside = {tuple(sorted(((0, 0, 0), e))) for e in ((4, 0, 0), (0, 4, 0), (0, 0, 4))}
            colors = [INK if tuple(sorted(s)) in inside else "#A9B4C0" for s in seg]
        node_colors = None
        if col:
            node_colors = {p: c for s, c in zip(seg, colors) for p in s}
        if letter == "a":
            node_colors = {p: (INK if p == (0, 0, 0) else "#A9B4C0") for s in seg for p in s}
        sv.lattice(cv, view, seg, INK, 9, 11, colors, node_colors)
        cv.close()
        cv.lines(x, 440, facts, 7, 1.28, color=INK)
        cv.line(x, 502, x + w - 34, 502, FAINT, 2)
        cv.text(x, 542, rule, 7, color=SOFT)
        tick(cv, x, 588, False)
        cv.text(x + 27, 588, says, 7)
        tick(cv, x, 632, True)
        cv.text(x + 27, 632, truth, 7)
        cv.close()
    cv.open("consequence")
    cv.rect(14, 668, 1802, 146, TINT[INK], r=12)
    rows = [("a", f"stiff along its axes (n = {P['sc']['exponent']['x']}) but free to shear"),
            ("b", f"E \u221d density\u00b2 along x, y and z"),
            ("c", f"E \u221d density in every direction, {P['fcc']['mechanisms']} local mechanisms"),
            ("d", f"E \u221d density\u00b2 along x, y and z"),
            ("e", "stiffness of the two adds up")]
    wrapped = {"a": ["Stiff along the axes,", "yet free to shear:", "n = 1 but not rigid"],
               "b": ["Struts must bend:", "E falls with density\u00b2", "along x, y and z"],
               "c": ["Rigid under all strains", f"despite {P['fcc']['mechanisms']} local", "mechanisms: n = 1"],
               "d": ["E falls with density\u00b2", "along x, y and z,", "whatever the name says"],
               "e": ["Each network carries", "its own share of load;", "it can shift freely"]}
    assert [P["bcc"]["exponent"][a] for a in "xyz"] == [2, 2, 2] == [P["octm"]["exponent"][a] for a in "xyz"]
    assert P["fcc"]["stretching"] and not P["sc"]["stretching"] and P["sc"]["exponent"]["x"] == 1
    for k, (letter, _) in enumerate(rows):
        cv.lines(k * w + 28, 708, wrapped[letter], 7, 1.42)
    cv.close()
    cv.save(OUT / "fig2_traps.svg")


def node_label(cv, view, p, text, out=28, color=INK, at=None):
    """Write a label beside a point, pushed away from the centre of the cube."""
    x, y = view(p)
    if at is None:
        dx, dy = x - view.cx, y - view.cy
        n = max((dx * dx + dy * dy) ** 0.5, 1)
        at = (out * dx / n, out * dy / n + 9)
    cv.text(x + at[0], y + at[1], text, 7, anchor="middle", color=color, halo=True)


def fig_overview(core, compared):
    cv = sv.Canvas(183, 117, "LatticeBench at a glance")
    lat, bcc_lat = textbook()["BCCz"], textbook()["body-centred cubic"]
    case = Case("BCCz", lat, (4, 4, 4), 2, ((2, 2, 2), (0, 0, 0)),
                ((1, 0, 0), (1, 1, 1), (1, 1, 0), (2, 1, 0)), False, 0.04)
    rng = np.random.default_rng(12)
    texts = {k: describe_case(case, k, "B000", rng)[1] for k in ("standard", "restated", "offset")}

    # ---- a: three descriptions
    cv.open("panel-a")
    cv.letter(14, 40, "a")
    cv.text(46, 40, "One lattice, three descriptions", 8, bold=True)
    titles = {"standard": "Standard drawing", "restated": "Restated drawing", "offset": "Offset list"}
    notes = {"standard": "tidy order, edge 1", "restated": "turned, renumbered, new units",
             "offset": "origin moved, each strut once"}
    for k, (kind, rec) in enumerate(texts.items()):
        x0 = 14 + 384 * k
        lines = rec["text"].split("\n")
        view = View(x0 + 180, 258, 192) if kind != "offset" else View(x0 + 176, 246, 132)
        cv.open(f"description-{kind}")
        cv.text(x0, 84, titles[kind], 7.5, bold=True)
        cv.text(x0, 114, notes[kind], 7, color=SOFT)
        sv.cube(cv, view)
        a = rec["a"]
        pts = {}
        for item in lines[2].split(": ", 1)[1].split("; "):
            tag, pos = item.split(" ", 1)
            pts[tag] = tuple(round(float(v) / a * 4) for v in pos.strip("()").split(", "))
        if kind != "offset":
            seg = [tuple(pts[t] for t in s_.split(" ")[1].split("-")) for s_ in lines[3].split(": ", 1)[1].split("; ")]
            sv.lattice(cv, view, seg, INK, 8, 11)
            places = {(2, 2, 2): (-36, 9), (4, 0, 4): (22, -14), (0, 4, 0): (-4, 34)}
            for tag, q in pts.items():
                node_label(cv, view, q, tag, 28, at=places.get(q))
        else:
            seg, colors = [], []
            for s_ in lines[3].split(": ", 1)[1].split("; "):
                u, rest = s_.split(" ", 1)[1].split("-", 1)
                v, off = rest[:-1].split("(")
                o = [int(t) for t in off.split(",")]
                far = tuple(pts[v][i] + 4 * o[i] for i in range(3))
                seg.append((pts[u], far))
            home = set(pts.values())
            nc = {q: (BLUE if q in home else "#A9B4C0") for s_ in seg for q in s_}
            colors = [BLUE if s_[0] in home and s_[1] in home else INK for s_ in seg]
            sv.lattice(cv, view, seg, INK, 8, 11, colors, nc)
            for (tag, q), at in zip(pts.items(), ((40, 12), (-34, -6))):
                node_label(cv, view, q, tag, 30, BLUE, at=at)
        first = lines[2].split(": ", 1)[1].split("; ")
        strut = lines[3].split(": ", 1)[1].split("; ")
        snippet = [lines[1].replace(" um", " \u00b5m"), first[0] + ",", first[1] + (", \u2026" if len(first) > 2 else ","),
                   strut[0] + ", \u2026"]
        cv.rect(x0, 392, 362, 158, TINT[INK], r=8)
        cv.lines(x0 + 12, 424, snippet, 7, 1.42, mono=False)
        cv.close()
    cv.close()

    # ---- b: questions
    cv.open("panel-b")
    cv.letter(1186, 40, "b")
    cv.text(1218, 40, "Twelve questions and three numbers", 8, bold=True)
    boxes = [("1", "Periodic bookkeeping", "NODES, STRUTS, COORD", "count every copy once", BLUE),
             ("2", "Global geometry", "DENSITY, NETWORKS, SYMMETRY", "see the infinite lattice", GREEN),
             ("3", "Rigidity", "MAXWELL, MECHANISMS, RIGID", "joints turn freely", ORANGE),
             ("4", "Elastic response", "EXPONENT, STIFFEST, REMOVAL", "joints are welded", PINK),
             ("5", "Numerical tier", "MODULUS, POISSON, SHARE", "answers are numbers", INK)]
    for k, (num, name, qs, gloss, c) in enumerate(boxes):
        y = 66 + 97.5 * k
        cv.open(f"level-{num}")
        cv.rect(1186, y, 630, 88, TINT[c], r=10)
        cv.rect(1186, y, 12, 88, c, r=0)
        cv.text(1214, y + 35, name if num == "5" else f"{num}  {name}", 7.5, bold=True, color=c)
        cv.text(1804, y + 35, gloss, 7, color=SOFT, anchor="end")
        cv.text(1214, y + 69, qs, 7)
        cv.close()
    cv.close()

    # ---- c: two codes
    cv.open("panel-c")
    cv.letter(14, 622, "c")
    cv.text(46, 622, "Every correct answer is computed twice", 8, bold=True)
    lanes = [("Integer lattice", ["exact positions", "and strut vectors"], "Code A",
              ["exact integer arithmetic", "ranks modulo two primes", "translation group of cycles", "Euler\u2013Bernoulli frame"], 652),
             ("Printed text", ["the characters that", "the model reads"], "Code B",
              ["floating-point numbers", "singular values", "blocks of 12 \u00d7 12 \u00d7 12 cells", "Timoshenko frame"], 906)]
    for name, sub, codename, does, y in lanes:
        cv.open("lane-" + codename[-1].lower())
        cv.rect(14, y + 40, 232, 128, PAPER, INK, 2.5, 10)
        cv.text(130, y + 84, name, 7.5, bold=True, anchor="middle")
        cv.lines(130, y + 116, sub, 7, 1.25, anchor="middle", color=SOFT)
        cv.arrow(250, y + 104, 296, y + 104)
        cv.rect(300, y, 330, 216, TINT[INK], r=10)
        cv.text(316, y + 38, codename, 7.5, bold=True)
        cv.lines(316, y + 78, does, 7, 1.42)
        cv.close()
    cv.path("M634 760 H668 V900", stroke=INK, width=3)
    cv.path("M634 1014 H668 V906", stroke=INK, width=3)
    cv.arrow(668, 887, 706, 887)
    cv.rect(710, 800, 176, 174, TINT[GREEN], GREEN, 2.5, 10)
    cv.lines(798, 842, [f"{compared:,}", "answers", "compared,", "none differ"], 7.5, 1.32, anchor="middle", bold=True, color=GREEN)
    cv.text(798, 1010, "key is frozen", 7, anchor="middle", color=SOFT)
    cv.close()

    # ---- d: diagnosis
    cv.open("panel-d")
    cv.letter(930, 622, "d")
    cv.text(962, 622, "A wrong answer shows which shortcut was taken", 8, bold=True)
    sc, bcc = properties(textbook()["simple cubic"]), properties(bcc_lat)
    corner = degrees(textbook()["simple cubic"])[(0, 0, 0)]
    rows = [("COORD", "corner of a simple cubic cell", str(corner), "3", "literal reading"),
            ("RIGID", "body-centered cubic", "yes" if bcc["stretching"] else "no", "yes" if bcc["maxwell"] >= 0 else "no", "counting rule"),
            ("NETWORKS", "two interlaced networks", "2", "1", "default")]
    xs = (930, 1420, 1560)
    for x, h in zip(xs, ("Question", "Correct", "Shortcut gives")):
        cv.text(x, 676, h, 7, color=SOFT)
    cv.line(930, 692, 1816, 692, FAINT, 2)
    for k, (q, what, right, short, name) in enumerate(rows):
        y = 730 + 76 * k
        cv.text(930, y, q, 7.5, bold=True)
        cv.text(930, y + 28, what, 7, color=SOFT)
        cv.text(1420, y + 10, right, 8, bold=True, color=GREEN)
        cv.text(1560, y + 10, short, 8, bold=True, color=ORANGE)
        cv.text(1636, y + 10, name, 7)
        cv.line(930, y + 44, 1816, y + 44, FAINT, 1.5)
    cv.rect(930, 972, 886, 172, TINT[INK], r=10)
    cv.lines(948, 1010, ["Each answer is matched with the correct procedure and with all shortcuts.",
                         "Maximum likelihood gives the share of answers that each procedure explains.",
                         "Six logical checks compare a model\u2019s answers with each other and need no",
                         "answer key, for example: a rigid lattice cannot have n = 2."], 7, 1.45)
    cv.close()
    cv.save(OUT / "fig1_overview.svg")


def network_of(lat):
    """A function that tells to which separate network a point of the infinite lattice belongs."""
    N, adj = lat.N, {n: [] for n in lat.nodes}
    for p, d in lat.struts:
        q = tuple((p[k] + d[k]) % N for k in range(3))
        adj[p].append((q, d))
        adj[q].append((p, tuple(-v for v in d)))
    place, part, base = {}, {}, []
    for root in lat.nodes:
        if root in place:
            continue
        place[root], part[root], stack, cycles = np.array(root), len(base), [root], []
        while stack:
            u = stack.pop()
            for v, d in adj[u]:
                x = place[u] + np.array(d)
                if v not in place:
                    place[v], part[v] = x, len(base)
                    stack.append(v)
                else:
                    cycles.append([int(c) for c in (x - place[v]) // N])
        rows, H = [r for r in cycles if any(r)], []             # Hermite form of the translation group
        for col in range(3):
            while sum(1 for r in rows if r[col]) > 1:
                top = min((r for r in rows if r[col]), key=lambda r: abs(r[col]))
                for r in rows:
                    if r is not top and r[col]:
                        f = r[col] // top[col]
                        for k in range(3):
                            r[k] -= f * top[k]
            top = next(r for r in rows if r[col])
            H.append(top)
            rows = [r for r in rows if r is not top and any(r)]
        base.append(H)

    def label(x):
        v = tuple(int(c) % N for c in x)
        c = [int(t) for t in (np.array(x) - place[v]) // N]
        for col, h in enumerate(base[part[v]]):
            f = c[col] // h[col]
            c = [c[k] - f * h[k] for k in range(3)]
        return part[v], tuple(c)
    return label


def fig_gallery(core):
    """All 27 lattices of the core set as they are drawn in one closed cell."""
    cv = sv.Canvas(183, 104, "The 27 lattices of the core set")
    w, h = 1830 / 9, 348
    for k, c in enumerate(core):
        lat = Lattice(4, tuple(sorted((tuple(p), tuple(d)) for p, d in c["struts"])))
        x0, y0 = (k % 9) * w, (k // 9) * h
        seg, where = segments(lat), network_of(lat)
        names = sorted({where(a) for a, _ in seg})
        assert len(names) == c["properties"]["networks"], c["key"]
        paint = dict(zip(names, (INK,) if len(names) == 1 else (BLUE, ORANGE, GREEN, PINK, "#8C6D31", "#56B4E9")))
        cv.open(c["key"])
        view = View(x0 + w / 2, y0 + 122, 166)
        sv.cube(cv, view, width=1.3)
        many = len(seg) > 40
        sv.lattice(cv, view, seg, INK, 4.6 if many else 6.5, 6.0 if many else 8.0, [paint[where(a)] for a, _ in seg],
                   {q: paint[where(q)] for s_ in seg for q in s_})
        t = c["truth"]
        cv.text(x0 + w / 2, y0 + 254, c["key"], 7.5, bold=True, anchor="middle")
        cv.text(x0 + w / 2, y0 + 282, f"{t['STRUTS']} struts", 7, anchor="middle")
        cv.text(x0 + w / 2, y0 + 308, "rigid" if t["RIGID"] == "yes" else "not rigid", 7, anchor="middle",
                color=GREEN if t["RIGID"] == "yes" else ORANGE)
        cv.close()
    cv.save(OUT / "figS1_gallery.svg")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    bench = ROOT / "data" / "benchmark"
    core = json.loads((bench / "lattices.json").read_text())
    items = [json.loads(line) for line in open(bench / "items.jsonl")]
    checked = sum(12 if r["module"] == "lattices" else 5 for r in items if r["kind"] in ("standard", "restated", "offset"))
    more = json.loads((ROOT / "data" / "results" / "validation.json").read_text())      # written by step 10
    assert more["disagreements"] == 0
    fig_overview(core, checked + more["answers"])
    fig_traps(core)
    fig_gallery(core)
    if shutil.which("rsvg-convert"):
        pdf = ROOT / "figures" / "pdf"
        pdf.mkdir(parents=True, exist_ok=True)
        for name in ("fig1_overview", "fig2_traps", "figS1_gallery"):
            subprocess.run(["rsvg-convert", "-f", "pdf1.5", "-o", str(pdf / f"{name}.pdf"), str(OUT / f"{name}.svg")], check=True)
    else:
        print("rsvg-convert not found: export the three SVG files as PDF with Inkscape or another drawing program")


if __name__ == "__main__":
    main()
