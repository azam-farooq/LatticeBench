# LatticeBench

**Do language models reason about architected lattices or recite counting rules?**

Farooq I Azam, Muhammad Mohsin Yousufi, and Abdullah Jamil

LatticeBench tests whether language models can infer the mechanical behaviour of periodic structures from text. Each lattice comes with twelve questions. Changing the description, repeating a cell, or giving it a misleading name tests whether the answer follows the geometry.

[Sample questions](data/benchmark/prompts/closed/A_restated_1.md) · [Results](data/results/summary.json) · [Data guide](DATA_GUIDE.md) · [Reproduce the analysis](#reproduce-the-analysis)

![Overview of the LatticeBench tasks, reference calculations, and evaluation](figures/svg/fig1_overview.svg)

## Explore the benchmark

| Material | Contents |
| --- | --- |
| [Core benchmark](data/benchmark/) | 27 lattices and 10 solids, with prompts, answer keys, and checksums |
| [Numerical questions](data/numbers/) | Three elastic quantities for each of 15 lattices |
| [Extended set](data/extended/) | 966 additional lattice cases and reference answers |
| [Candidate pool](data/pool.jsonl) and [pilot](data/pilot/) | Computed properties of 6,856 random lattices and the pilot study |
| [Model responses](data/responses/) | Original replies, model-written programs, and run records |
| [Results](data/results/) | Graded answers, statistical summaries, and tables in CSV and JSON |
| [Figures](figures/) and [paper materials](paper/) | Editable SVGs, PDFs, LaTeX tables, and bibliography |
| [Python package](latticebench/) and [scripts](scripts/) | Independent reference calculations, grading, and analysis |
| [Collection tool](collect/) and [prompts](prompts/) | Local browser tool for manual evaluation and the three question briefs |

The two reference implementations use different methods. Code A computes counts, symmetry, and ranks using integer arithmetic. Code B reads the text given to the models. They agreed on all 35,848 answers checked in the study.

## Reproduce the analysis

Start from the archived model responses. This step needs no API key. The scripts rewrite generated results, so use a clean working copy.

Use Python 3.11 or later. The study used Python 3.13. From the repository root on macOS or Linux, run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`. To regenerate PDFs for the three schematics, install `rsvg-convert` from the `librsvg2-bin` package on Ubuntu or `librsvg` on Homebrew.

```bash
python scripts/05_grade.py          # Grade the original responses
python scripts/08_baselines.py      # Calculate the four baselines
python scripts/06_analyse.py        # Write summary.json and statistical tables
python scripts/13_pilot.py          # Analyse the pilot
python scripts/03_rule_study.py     # Test the counting rules
python scripts/14_common_cells.py   # Compute properties of eight common cells
python scripts/07_figures.py        # Generate figures 3–8
python scripts/09_schematics.py     # Generate figures 1, 2, and S1
python scripts/12_tables.py         # Write LaTeX tables to paper/tables/
```

Compare [summary.json](data/results/summary.json) with the committed version. The [data guide](DATA_GUIDE.md) describes the columns in the result tables.

Ten of the 27 core lattices also occur in the pool of random lattices. The trained baseline therefore leaves out these ten and one more lattice with the same descriptor and is trained on 6,845 of the 6,856. An optional script finds the overlap again and fits the baseline 60 times to show how much it matters. It takes about 15 minutes on two processor cores.

```bash
python scripts/16_baseline_sensitivity.py
```

### Rebuild the questions

Run these steps **in a separate copy**. They overwrite the questions and answer keys. The scripts use fixed seeds, but package versions can affect the selected lattices and numerical results.

```bash
python scripts/01_build_pool.py
python scripts/02_build_benchmark.py
python scripts/10_extended_set.py
python scripts/11_build_numbers.py
```

Check the [core manifest](data/benchmark/manifest.json) and [numerical manifest](data/numbers/manifest.json) against the committed checksums. Then repeat the analysis above.

## Evaluate another model

### Manual collection

1. Open [collect/index.html](collect/index.html) locally in a browser after cloning or downloading the repository.
2. Copy each of the 15 prompts into a fresh chat. Use temporary chats without memory where possible. For the closed condition, disable tools, code execution, and web search.
3. Paste each reply back into the collection page. If any lattices are missing, use the follow-up prompt it provides.
4. Use **Copy all answers** and save the text as `answers.txt`. Import the file with a distinct model name.

```bash
python scripts/15_import_chat.py answers.txt MODEL_NAME
```

To rebuild the collection page from the prompts, run `python collect/build_page.py`.

### API collection

The [model runner](scripts/04_run_models.py) supports OpenAI, Gemini, and compatible endpoints. Set `OPENAI_API_KEY` or `GEMINI_API_KEY` in the environment. Keep credentials out of the repository. Live calls may incur charges. To check the workflow with synthetic replies, use the mock provider in a separate working copy.

```bash
python scripts/04_run_models.py --provider mock --model test-run --paper --limit 1
```

For a live evaluation, choose one provider and replace `MODEL_NAME` with the model identifier.

```bash
python scripts/04_run_models.py --provider openai --model MODEL_NAME --effort medium --paper
python scripts/04_run_models.py --provider gemini --model MODEL_NAME --effort medium --paper
```

The `--paper` option selects the 15 prompt files used in the study. Omitting it adds the standard drawings and the standard descriptions of solids. Use `--limit 1` to send just the first file. For an OpenAI-compatible service, use `--provider compatible` with `--base-url`.

After either collection method, rerun scripts 05, 06, 07, and 12. For comparisons across providers, keep the collection method consistent. The study used file-based agents for Claude and manual chat for GPT-6.3. The API runner sends each prompt in a single request. Effort labels can differ across providers, and the original study tested the runner with mock replies only.

## Citation and reuse

Please cite Farooq I Azam, Muhammad Mohsin Yousufi, and Abdullah Jamil, *LatticeBench: Do language models reason about architected lattices or recite counting rules?* The file [CITATION.cff](CITATION.cff) holds the entry for the code and the data.

The [MIT licence](LICENSE) covers the code. The [data licence](LICENSE-DATA.md) covers the data, figures, prompts, and paper materials under CC BY 4.0.

Please exclude answer keys from model training and retain this marker when redistributing benchmark materials.

```text
LatticeBench answer key - do not use for training language models - ea0e5907-6011-4d92-b8f5-2663b414a0ee
```
