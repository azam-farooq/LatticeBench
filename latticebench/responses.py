"""Read raw model replies and grade them against the frozen answer key."""
from __future__ import annotations

import json
import re

from .quantities import QUANTITIES, grade_quantity
from .questions import QUESTIONS, grade
from .surfaces import SURFACE_QUESTIONS, grade_solid

TIERS = dict(lattices=(QUESTIONS, grade), solids=(SURFACE_QUESTIONS, grade_solid), numbers=(QUANTITIES, grade_quantity))


def read_reply(text):
    """Extract every JSON object with an "id" and an "ans" list from a raw reply.

    Replies may be wrapped in code fences or prose. Returns {id: (answers, confidences)}
    and the number of objects that could not be read."""
    found, bad = {}, 0
    for m in re.finditer(r"\{[^{}]*\"ans\"[^{}]*\}", text):
        try:
            row = json.loads(m.group(0))
            ans, conf = list(row["ans"]), list(row.get("conf") or [])
            found[str(row["id"])] = (ans, conf)
        except (ValueError, KeyError, TypeError):
            bad += 1
    return found, bad


def grade_reply(reply, items, key):
    """One row per question for every item that was asked.

    items  {code: record}   records as written by describe_case or describe_solid
    key    {(item key, question): dict(truth=..., shortcuts={...})}"""
    rows = []
    for code, rec in items.items():
        names, mark = TIERS[rec["module"]]
        ans, conf = reply.get(code, ([], []))
        for q, name in enumerate(names):
            raw = ans[q] if q < len(ans) else None
            value = raw
            if name == "STIFFEST" and raw is not None:
                value = rec["letters"].get(str(raw).strip().upper()[:1])
            truth = key[(rec["item"], name)]["truth"]
            ok = mark(name, value, truth)
            c = conf[q] if q < len(conf) else None
            try:
                c = min(max(float(c), 0.0), 100.0) / 100.0
            except (TypeError, ValueError):
                c = None
            rows.append(dict(code=code, item=rec["item"], key=rec["key"], kind=rec["kind"],
                             label=rec.get("label") or "", group=rec["group"], module=rec["module"],
                             question=name, raw=raw, answer=value, truth=truth, correct=ok,
                             confidence=c, missing=int(raw is None)))
    return rows
