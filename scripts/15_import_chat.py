"""Step 15 (optional). Turn answers that were collected by hand in a chat window into reply files.

Usage:  python scripts/15_import_chat.py ANSWERS NAME

ANSWERS is one of three things:
  * the records of the collection page (one JSON object per line with "id" and "data"),
  * the text of its button "Copy all answers",
  * any text that holds the answer lines, in any order and with anything between them.
Every lattice has a code of its own, so that each line finds its question file by itself.
The replies are written to data/responses/NAME/closed/. Nothing in them is changed, except in
the third case, where only the answer lines are kept. Afterwards run the steps 05, 06, 07 and 12.
"""
import datetime
import json
import pathlib
import re
import sys

STEMS = [f"A_restated_{k}" for k in range(1, 6)] + [f"F_numbers_{k}" for k in (1, 2, 3)] \
    + [f"B_offset_{k}" for k in (1, 2, 3)] + ["C_named_1", "E_repeat_1", "E_repeat_2", "S_solids_restated_1"]


def straight(s):
    """Typographic quotation marks, special spaces and minus signs back to plain characters."""
    s = re.sub("[\u201c\u201d\u201e\u201f]", '"', s)
    s = re.sub("[\u00a0\u202f\u2009]", " ", s)
    return re.sub(r"[\u2212\u2013](?=\s*\d)", "-", s)


def codes(root):
    out = {}
    for part in ("benchmark", "numbers"):
        files = json.loads((root / "data" / part / "manifest.json").read_text())["files"]
        out.update({s: files[f"closed/{s}.md"]["codes"] for s in STEMS if f"closed/{s}.md" in files})
    return out


def records(text):
    """{stem: dict(text, again, tools, t)} and the facts about the model, from any of the three forms."""
    rows = {}
    for line in text.splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if isinstance(r, dict) and isinstance(r.get("data"), dict):
            rows[str(r.get("id", "")).split("/")[-1]] = r["data"]
    if any(re.fullmatch(r"q\d\d", k) for k in rows):
        return ({STEMS[int(k[1:]) - 1]: v for k, v in rows.items() if re.fullmatch(r"q\d\d", k) and v.get("text", "").strip()},
                rows.get("info", {}))
    parts = re.split(r"^=== q(\d\d) (\w+)([^\n]*)\n", text, flags=re.M)
    if len(parts) > 1:
        info = dict(re.findall(r"^(model|level|note): (.*)$", parts[0], re.M))
        got = {}
        for _, stem, rest, body in zip(*[iter(parts[1:])] * 4):
            first, _, second = body.partition("\n--- second request\n")
            got[stem] = dict(text=first.strip(), again=second.strip(), tools="tool" in rest, t=rest.split("|")[-1].strip())
        return got, info
    return None, {}


def moment(t):
    """Milliseconds since 1970, as the page stores them, in a readable form."""
    if isinstance(t, (int, float)) and t:
        return datetime.datetime.fromtimestamp(t / 1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return str(t or "")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    name = re.sub(r"[^\w.-]", "_", sys.argv[2])
    root = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else pathlib.Path(__file__).resolve().parents[1]).resolve()
    want = codes(root)
    got, info = records(text)
    if got is None:                                       # any text: sort the answer lines by their codes
        got, home = {}, {c: s for s, cs in want.items() for c in cs}
        for m in re.finditer(r'\{[^{}]*"ans"[^{}]*\}', straight(text)):
            c = re.search(r'"id"\s*:\s*"(\w+)"', m.group(0))
            if c and c.group(1) in home:
                r = got.setdefault(home[c.group(1)], dict(text="", again="", tools=False, t=""))
                r["text"] += m.group(0) + "\n"
    folder = root / "data" / "responses" / name / "closed"
    folder.mkdir(parents=True, exist_ok=True)
    for stem in STEMS:
        r = got.get(stem)
        if not r:
            print(f"{stem:22s} no answer yet")
            continue
        (folder / f"{stem}.txt").write_text(r["text"], encoding="utf-8")
        again = str(r.get("again") or "")
        if again.strip():
            (folder / f"{stem}.again.txt").write_text(again, encoding="utf-8")
        meta = dict(route="by hand in a chat window", model=info.get("model", ""), effort=info.get("level", ""),
                    note=info.get("note", ""), tool_noticed=bool(r.get("tools")), saved=moment(r.get("t")))
        (folder / f"{stem}.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
        seen = [c for c in want[stem] if re.search(rf'"id"\s*:\s*"{c}"', straight(r["text"] + "\n" + again))]
        print(f"{stem:22s} {len(seen)} of {len(want[stem])}" + ("  a tool was used" if r.get("tools") else ""))
    print("model:", info.get("model", "?"), "| level:", info.get("level", "?"), "| note:", info.get("note", ""))


if __name__ == "__main__":
    main()
