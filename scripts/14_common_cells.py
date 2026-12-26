"""Step 14. Common unit cells: the count of a free-standing frame against the exact properties.

Usage:  python scripts/14_common_cells.py
Output: data/results/common_cells.csv

The last column gives the count for the same lattice drawn from an origin that is shifted by
half a cell edge along x. It is empty if the lattice cannot be drawn in one closed cell there.
"""
import itertools
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from latticebench.frame import frame_stiffness, radius_for          # noqa: E402
from latticebench.lattice import Lattice                            # noqa: E402
from latticebench.questions import properties, young                # noqa: E402

CORNERS = list(itertools.product((0, 4), repeat=3))


def cell(pairs):
    return Lattice.make([(a, tuple(np.subtract(b, a))) for a, b in pairs], 4)


def body():
    return [((2, 2, 2), c) for c in CORNERS]


def faces(axes):
    """Diagonals of the faces normal to the given axes, with a node in the centre of each face."""
    out = []
    for axis in axes:
        for v in (0, 4):
            centre = tuple(v if k == axis else 2 for k in range(3))
            out += [(centre, c) for c in CORNERS if c[axis] == v]
    return out


def edges(axes):
    return [(c, tuple(4 if k == axis else c[k] for k in range(3))) for axis in axes for c in CORNERS if c[axis] == 0]


def octahedron():
    f = [tuple(v if k == axis else 2 for k in range(3)) for axis in range(3) for v in (0, 4)]
    return [(a, b) for a, b in itertools.combinations(f, 2) if sum(x != y for x, y in zip(a, b)) == 2]


CELLS = {
    "Simple cubic": edges((0, 1, 2)),
    "BCC": body(),
    "BCCZ": body() + edges((2,)),
    "FCC, all six faces": faces((0, 1, 2)),
    "FCC, four side faces": faces((0, 1)),
    "FCCZ, four side faces": faces((0, 1)) + edges((2,)),
    "BFCC, four side faces": body() + faces((0, 1)),
    "Octet truss": faces((0, 1, 2)) + octahedron(),
}


def drawn_count(lat):
    seg = lat.box_segments()
    if seg is None:
        return None, None, None
    nodes = {a for a, _, _ in seg} | {b for _, b, _ in seg}
    return len(seg), len(nodes), len(seg) - 3 * len(nodes) + 6


def main():
    rows = []
    for name, pairs in CELLS.items():
        lat = cell(pairs)
        p = properties(lat)
        C = frame_stiffness(lat, radius_for(lat, 0.01))
        E = [young(C, a) for a in np.eye(3)]
        b, j, count = drawn_count(lat)
        moved = drawn_count(lat.transform(np.eye(3, dtype=int), (2, 0, 0)))[2]
        rows.append(dict(cell=name, struts_drawn=b, nodes_drawn=j, count_drawn=count, struts=p["b"], nodes=p["j"],
                         count_periodic=p["maxwell"], mechanisms=p["mechanisms"], selfstress=p["selfstress"],
                         free_strains=p["soft_strains"], rigid="yes" if p["soft_strains"] == 0 else "no",
                         nx=p["exponent"]["x"], ny=p["exponent"]["y"], nz=p["exponent"]["z"],
                         Ex=E[0], Ey=E[1], Ez=E[2], count_drawn_from_shifted_origin=moved))
    t = pd.DataFrame(rows)
    (ROOT / "data" / "results").mkdir(parents=True, exist_ok=True)
    t.to_csv(ROOT / "data" / "results" / "common_cells.csv", index=False)
    print(t.to_string())


if __name__ == "__main__":
    main()
