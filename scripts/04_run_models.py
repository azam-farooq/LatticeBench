"""Step 4 (optional). Put the LatticeBench questions to a model that you have access to.

This is the script for models from other companies. It needs Python 3.9 or later and
nothing else. Your key is read from an environment variable and is never written to disk.

    # OpenAI models
    export OPENAI_API_KEY=...            (Windows: set OPENAI_API_KEY=...)
    python scripts/04_run_models.py --provider openai --model MODEL_NAME --effort medium

    # Google Gemini models
    export GEMINI_API_KEY=...
    python scripts/04_run_models.py --provider gemini --model MODEL_NAME --effort medium

    # Any service with an OpenAI-style chat interface (many open-weight models)
    export COMPATIBLE_API_KEY=...
    python scripts/04_run_models.py --provider compatible --base-url https://HOST/v1 --model MODEL_NAME

    # A test without any key: every answer is made up, so that you can see the files
    python scripts/04_run_models.py --provider mock --model test

The script sends every file of data/benchmark/prompts/closed/ and data/numbers/prompts/closed/
once (A restated drawing, B offset list, C misleading name, D standard drawing, E repeat,
F numbers, S curved solids; --parts ACF sends only some of them, --paper exactly the 15
files that the paper used) and stores the untouched reply in
data/responses/MODEL_NAME/closed/. If a reply leaves out a whole lattice, that lattice is
asked once more on its own, and the reply is stored as <question file>.again.txt.
The script can be stopped and started again: files that already have a reply are skipped.
Afterwards run

    python scripts/05_grade.py
    python scripts/06_analyse.py
    python scripts/07_figures.py
    python scripts/12_tables.py

and the new model appears in all tables and data figures.
"""
import argparse
import concurrent.futures as cf
import json
import os
import pathlib
import random
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
INSTRUCTION = ("Answer the questions below. Work everything out yourself by reasoning. "
               "Reply with the JSON lines that the text asks for and nothing else.\n\n")


def split_prompt(text):
    """The brief of a question file and its sections, one per lattice or solid."""
    parts = re.split(r"^(?=### (?:Lattice|Solid) \w+)", text, flags=re.M)
    return parts[0], {re.match(r"### \w+ (\w+)", x).group(1): x for x in parts[1:]}


def left_out(text, reply):
    """Codes of a question file for which the reply holds no line."""
    return [c for c in split_prompt(text)[1] if not re.search(rf'"id"\s*:\s*"{c}"', reply)]


def ask_again_prompt(text, codes):
    """The same brief with only the given lattices."""
    brief, sections = split_prompt(text)
    return brief + "".join(sections[c] for c in codes)


def post(url, headers, body, timeout):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def key_from(name):
    value = os.environ.get(name)
    if not value:
        sys.exit(f"Set the environment variable {name} to your key first.")
    return value


def ask_openai(a, prompt):
    body = {"model": a.model, "input": prompt}
    if a.effort:
        body["reasoning"] = {"effort": a.effort}
    out = post("https://api.openai.com/v1/responses", {"Authorization": "Bearer " + key_from("OPENAI_API_KEY")},
               body, a.timeout)
    text = "".join(c.get("text", "") for o in out.get("output", []) if o.get("type") == "message"
                   for c in o.get("content", []))
    return text, out


def ask_gemini(a, prompt):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    if a.effort:
        body["generationConfig"] = {"thinkingConfig": {"thinkingLevel": a.effort}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent"
    out = post(url, {"x-goog-api-key": key_from("GEMINI_API_KEY")}, body, a.timeout)
    parts = out["candidates"][0].get("content", {}).get("parts", [])
    return "".join(p.get("text", "") for p in parts if not p.get("thought")), out


def ask_compatible(a, prompt):
    if not a.base_url:
        sys.exit("--provider compatible needs --base-url")
    body = {"model": a.model, "messages": [{"role": "user", "content": prompt}]}
    if a.effort:
        body["reasoning_effort"] = a.effort
    out = post(a.base_url.rstrip("/") + "/chat/completions",
               {"Authorization": "Bearer " + key_from("COMPATIBLE_API_KEY")}, body, a.timeout)
    return out["choices"][0]["message"]["content"], out


def ask_mock(a, prompt):
    rng, lines = random.Random(len(prompt)), []
    found = re.findall(r"^### (?:Lattice|Solid) (\w+)( \()?", prompt, re.M)
    for code, kind in found[:-1] if rng.random() < 0.3 and len(found) > 1 else found:   # sometimes one is left out
        if "1. MODULUS" in prompt:
            ans = [rng.randint(1, 2000), 0.3, 50]
        elif kind:
            ans = [rng.randint(1, 9), rng.randint(3, 30), rng.randint(3, 12), round(rng.uniform(1, 20), 2), 1, 48,
                   rng.randint(-6, 9), rng.randint(0, 6), rng.choice(["yes", "no"]), rng.choice([1, 2]),
                   rng.choice("ABCDE"), rng.choice("ABCD")]
        else:
            ans = [50, 1, 1, 48, rng.choice(["yes", "no"])]
        lines.append(json.dumps({"id": code, "ans": ans, "conf": [50] * len(ans)}))
    return "\n".join(lines), {"mock": True}


PROVIDERS = dict(openai=ask_openai, gemini=ask_gemini, compatible=ask_compatible, mock=ask_mock)


def one(a, path, folder):
    text = path.read_text(encoding="utf-8")
    message = send(a, text, folder / path.stem)
    first = folder / (path.stem + ".txt")
    if first.exists():
        codes = left_out(text, first.read_text(encoding="utf-8"))
        if codes:
            message += f"; asked again for {', '.join(codes)}: "
            message += send(a, ask_again_prompt(text, codes), folder / (path.stem + ".again"))
    return path.stem, message


def send(a, text, target):
    raw, txt = target.with_name(target.name + ".json"), target.with_name(target.name + ".txt")
    if txt.exists() and txt.stat().st_size:
        return "already there"
    prompt = INSTRUCTION + text
    for attempt in range(a.retries):
        try:
            start = time.time()
            reply, out = PROVIDERS[a.provider](a, prompt)
            meta = dict(provider=a.provider, model=a.model, effort=a.effort, seconds=round(time.time() - start, 1),
                        date=time.strftime("%Y-%m-%d"), response=out)
            raw.write_text(json.dumps(meta, indent=1), encoding="utf-8")
            txt.write_text(reply, encoding="utf-8")
            return f"{meta['seconds']} s"
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            if e.code in (400, 401, 403, 404):
                return f"refused ({e.code}): {detail}"
            wait = 2 ** attempt * 5
        except (urllib.error.URLError, TimeoutError, KeyError, IndexError) as e:
            detail, wait = str(e)[:300], 2 ** attempt * 5
        time.sleep(wait)
    return "failed after several tries: " + detail


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--provider", choices=PROVIDERS, required=True)
    p.add_argument("--model", required=True, help="the exact model name that the provider uses")
    p.add_argument("--effort", default="", help="thinking effort, such as low, medium or high; empty = default")
    p.add_argument("--base-url", default="")
    p.add_argument("--parallel", type=int, default=4)
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--retries", type=int, default=6)
    p.add_argument("--parts", default="", help="letters of the question files to send, such as ACF; empty = all")
    p.add_argument("--paper", action="store_true", help="send exactly the 15 question files that the paper used (no standard descriptions)")
    p.add_argument("--limit", type=int, default=0, help="only the first N files, for a cheap first try")
    a = p.parse_args()
    files = [f for part in ("benchmark", "numbers")
             for f in sorted((ROOT / "data" / part / "prompts" / "closed").glob("*.md"))
             if (not a.parts or f.name[0] in a.parts.upper()) and not (a.paper and "standard" in f.name)]
    if a.limit:
        files = files[:a.limit]
    if not files:
        sys.exit("No question files found.")
    name = re.sub(r"[^\w.-]", "_", a.model) + (f"-{a.effort}" if a.effort else "")
    folder = ROOT / "data" / "responses" / name / "closed"
    folder.mkdir(parents=True, exist_ok=True)
    with cf.ThreadPoolExecutor(a.parallel) as pool:
        for stem, message in pool.map(lambda f: one(a, f, folder), files):
            print(f"{stem}: {message}", flush=True)
    print(f"Replies are in {folder}")


if __name__ == "__main__":
    main()
