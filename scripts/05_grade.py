"""Step 5. Grade every raw reply against the frozen answer key.

Usage:  python scripts/05_grade.py
Input:  data/responses/<model>/<closed or code>/<question file>.txt
Output: data/results/graded.csv     one row per model, condition, description and question
        data/results/runs.csv       one row per question file: replies read, answers missing

The folder name is the model name used in all tables. Where a first reply left out a whole
lattice, the answer to the second request (<question file>.again.txt) is used for that lattice
alone. Anything still missing counts as wrong and is reported in runs.csv.
"""
import ast
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.responses import grade_reply, read_reply      # noqa: E402


def value(text):
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text


def main():
    bench, items, key, manifest = ROOT / "data" / "benchmark", {}, {}, {}
    for part in (bench, ROOT / "data" / "numbers"):
        for line in open(part / "items.jsonl"):
            r = json.loads(line)
            items[r["item"]] = r
        for row in csv.DictReader(open(part / "answer_key.csv")):
            key[(row["item"], row["question"])] = dict(truth=value(row["truth"]), shortcuts=json.loads(row["shortcuts"]))
        manifest.update(json.loads((part / "manifest.json").read_text())["files"])
    size = {r["key"]: r["properties"]["b"] for r in json.loads((bench / "lattices.json").read_text())}

    rows, runs = [], []
    for model in sorted(p for p in (ROOT / "data" / "responses").iterdir() if p.is_dir()):
        if model.name.startswith("test"):
            continue
        for cond in sorted(p for p in model.iterdir() if p.is_dir()):
            for reply in sorted(cond.glob("*.txt")):
                if reply.stem.endswith(".again"):
                    continue
                entry = manifest.get(f"{cond.name}/{reply.stem}.md")
                if entry is None:
                    print("unknown question file:", reply)
                    continue
                asked = {c: items[i] for c, i in zip(entry["codes"], entry["items"])}
                answers, bad = read_reply(reply.read_text(encoding="utf-8"))
                first = sum(c in answers for c in asked)
                second = reply.with_name(reply.stem + ".again.txt")
                if second.exists():
                    more, bad2 = read_reply(second.read_text(encoding="utf-8"))
                    answers.update({c: a for c, a in more.items() if c not in answers})
                    bad += bad2
                got = grade_reply(answers, asked, key)
                for g in got:
                    g.update(model=model.name, condition=cond.name, file=reply.stem, struts=size.get(g["key"], ""),
                             shortcuts=json.dumps(key[(g["item"], g["question"])]["shortcuts"]))
                rows += got
                runs.append(dict(model=model.name, condition=cond.name, file=reply.stem, asked=len(asked),
                                 answered_at_once=first, answered=sum(c in answers for c in asked), unreadable=bad,
                                 missing_answers=sum(g["missing"] for g in got),
                                 accuracy=round(sum(g["correct"] for g in got) / len(got), 4)))
    out = ROOT / "data" / "results"
    out.mkdir(parents=True, exist_ok=True)
    cols = ["model", "condition", "file", "module", "item", "key", "group", "struts", "kind", "label", "code",
            "question", "raw", "answer", "truth", "correct", "confidence", "missing", "shortcuts"]
    with open(out / "graded.csv", "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    with open(out / "runs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["model", "condition", "file", "asked", "answered_at_once", "answered", "unreadable",
                               "missing_answers", "accuracy"])
        w.writeheader()
        w.writerows(runs)
    print(len(rows), "graded answers from", len(runs), "question files")


if __name__ == "__main__":
    main()
