"""Build collect/index.html: a page for testing a model by hand in a chat window.

Usage:  python collect/build_page.py
Input:  collect/page.src.html and the 15 question files that the paper used
Output: collect/index.html, one file that opens in any browser

The page copies one question file at a time, with the opening sentences below, and checks that
no lattice is missing in the answers. The checksums make sure that the question files are unchanged.
"""
import hashlib
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent / "data"
INTRO = ("Answer the questions below. Work everything out yourself by reasoning. Do not run code, do not search "
         "the web and do not use any other tool. Reply with the JSON lines that the text asks for and nothing else.\n\n")
ORDER = [("benchmark", f"A_restated_{k}") for k in range(1, 6)] + [("numbers", f"F_numbers_{k}") for k in (1, 2, 3)] \
    + [("benchmark", f"B_offset_{k}") for k in (1, 2, 3)] + [("benchmark", "C_named_1")] \
    + [("benchmark", f"E_repeat_{k}") for k in (1, 2)] + [("benchmark", "S_solids_restated_1")]

briefs, questions = {}, []
for part, stem in ORDER:
    entry = json.loads((ROOT / part / "manifest.json").read_text())["files"][f"closed/{stem}.md"]
    raw = (ROOT / part / "prompts" / "closed" / f"{stem}.md").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == entry["sha256"], stem
    pieces = re.split(r"^(?=### (?:Lattice|Solid) \w+)", raw.decode("utf-8"), flags=re.M)
    kind = "solids" if stem.startswith("S_") else "numbers" if stem.startswith("F_") else "lattices"
    assert briefs.setdefault(kind, pieces[0]) == pieces[0], stem
    parts = [[re.match(r"### \w+ (\w+)", p).group(1), p] for p in pieces[1:]]
    assert [c for c, _ in parts] == entry["codes"], stem
    assert (briefs[kind] + "".join(p for _, p in parts)).encode() == raw, stem
    questions.append(dict(file=stem, brief=kind, parts=parts))
    print(f"{stem:22s} {len(parts):2d} parts, {len(INTRO) + len(raw.decode()):5d} characters with the opening lines")
assert len(questions) == 15
blob = json.dumps(dict(intro=INTRO, briefs=briefs, questions=questions), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
page = (HERE / "page.src.html").read_text(encoding="utf-8")
assert page.count("__DATA__") == 1
out = HERE / "index.html"
out.write_text(page.replace("__DATA__", blob), encoding="utf-8")
print(out.name, out.stat().st_size, "bytes")
