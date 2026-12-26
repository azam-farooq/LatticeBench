"""Step 13. The pilot: six small lattices at two reasoning efforts.

The pilot was used to choose the size of the lattices and the effort. Its lattices are not
part of the benchmark. The correct answers are computed here from the printed text by Code B.

Usage:  python scripts/13_pilot.py
Input:  data/pilot/questions.md, data/pilot/<model>-<effort>.jsonl
Output: data/results/pilot.csv
"""
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench import fromtext                                          # noqa: E402
from latticebench.questions import QUESTIONS, grade, share_class            # noqa: E402
from latticebench.responses import read_reply                               # noqa: E402


def key_from_text(text):
    b = fromtext.answers(text)
    E = b["E"]
    best = "E" if max(E.values()) <= 1.10 * min(E.values()) else max(E, key=E.get)
    return dict(NODES=b["nodes"], STRUTS=b["struts"], COORD=b["coord"], DENSITY=b["density"], NETWORKS=b["networks"],
                SYMMETRY=b["symmetry"], MAXWELL=b["maxwell"], MECHANISMS=b["mechanisms"], RIGID="yes" if b["rigid"] else "no",
                EXPONENT=int(round(b["slope"])), STIFFEST=best, REMOVAL=share_class(b["ratio"]))


def main():
    parts = (ROOT / "data" / "pilot" / "questions.md").read_text().split("\n### Lattice ")[1:]
    key = {p.split()[0]: key_from_text("### Lattice " + p.strip()) for p in parts}
    rows = []
    for f in sorted((ROOT / "data" / "pilot").glob("*.jsonl")):
        model, effort = f.stem.rsplit("-", 1)
        replies, _ = read_reply(f.read_text())
        right = {q: 0 for q in QUESTIONS}
        for code, truth in key.items():
            ans = replies.get(code, ([], []))[0]
            for k, q in enumerate(QUESTIONS):
                a = ans[k] if k < len(ans) else None
                right[q] += int(str(a).strip().upper()[:1] == truth[q]) if q == "STIFFEST" else grade(q, a, truth[q])
        rows.append(dict(model=model, effort=effort, answers=12 * len(key), right=sum(right.values()),
                         accuracy=round(sum(right.values()) / (12 * len(key)), 4), **right))
    (ROOT / "data" / "results").mkdir(parents=True, exist_ok=True)
    with open(ROOT / "data" / "results" / "pilot.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for c, t in key.items():
        print(c, list(t.values()))
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
