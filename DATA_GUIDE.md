# Guide to the data files

All tables are plain CSV files: the first line names the columns, and every spreadsheet program can
open them. Files that end in `.jsonl` hold one JSON record per line. Files that end in `.gz` are
compressed; programs such as 7-Zip or the command `gunzip` unpack them.

## Words that return in many files

| Word | Meaning |
|---|---|
| `key` | Name of a lattice (L01 to L27), of a solid (Q01 to Q10) or of a lattice of the extended set (X0000 ...) |
| `item` | One description of one lattice, for example `L05-restated` |
| `code` | The four-character name under which a description appears in the question files, so that a model cannot see which descriptions belong together |
| `kind` | `standard`, `restated` (turned, renumbered, new units), `offset` (every strut once, with the cell in which it ends), `repeat` (the restated text again under a new code), `named` (the restated text with a false name), `numbers` (numerical tier) |
| `group` | `textbook` (called *named* in the paper), `impostor` (called *altered* in the paper), `random 16`, `random 32`, `random 64` |
| `module` | `lattices` (twelve questions), `numbers` (three numerical questions) or `solids` (five questions) |
| `condition` | `closed` (reasoning alone) or `code` (the model wrote and ran its own program) |
| `lo`, `hi` | Ends of the 95 % interval |

## The twelve questions, the three numbers and the five questions on solids

| Question | Form of the answer |
|---|---|
| NODES, STRUTS, COORD | whole numbers |
| DENSITY | percent; right if within 3 % of the correct value |
| NETWORKS, SYMMETRY, MAXWELL, MECHANISMS | whole numbers |
| RIGID | yes or no |
| EXPONENT | 1 or 2 |
| STIFFEST | 0 to 3 = position of the direction in the stored list, 4 = the four moduli are equal within 10 % |
| REMOVAL | A more than 95 %, B 50 to 95 %, C 10 to 50 %, D less than 10 % of the modulus is left |
| MODULUS | millionths of the modulus of the solid; right within 10 % |
| POISSON | right within 0.05 |
| SHARE | percent of the modulus that is left; right within 5 percentage points |
| VOLUME | percent; right within 3 percentage points |
| SOLIDNETS, VOIDNETS, SYMMETRY, SWAP | whole numbers; SWAP is yes or no |

In the question files the four directions carry the letters A to D in an order that changes from
description to description, and E means equal. The grading script translates the letters back into
the positions 0 to 4.

## Shortcuts (column `shortcuts`)

The answer key stores, for each question, the answers that a reader would give who takes a shortcut.

| Short name | Shortcut |
|---|---|
| LIT | the drawing is counted as it is printed, as if the cell did not repeat |
| RULE | counting rule: the shortfall of `b - 3j + 3` gives the mechanisms; `b - 3j + 6` for MAXWELL |
| RULE-M | `b - 3j + 3` of zero or more means rigid and n = 1 |
| RULE-Z | twelve struts per node on average mean rigid and n = 1 |
| CLASS | rigid means n = 1, not rigid means n = 2 |
| DEF | default: one network, all 48 symmetry operations, a Poisson's ratio of 0.3 |
| AFF | affine estimate: every strut follows the overall strain |
| NAME | the answer that holds for the lattice in the false name |
| TRUSS | exact calculation with ball joints, that is, without bending |

## `data/benchmark`

* `lattices.json`: the 27 lattices. `struts` lists every strut once as start point and vector on a grid
  of 4 points per cell edge. `marked_node`, `load_axis`, `marked_strut` and `directions` are the
  objects that the questions refer to, `r_over_a` is the strut radius divided by the cell edge,
  `truth` holds the correct answers and `properties` further computed values.
* `solids.json`: the ten solids with their formulas and correct answers.
* `items.jsonl`: every description. `text` is what the model reads, `op` the cube operation (a 3 by 3
  matrix, row by row), `shift` the shift of the origin, `letters` the order of the directions.
* `answer_key.csv`: `item`, `question`, `truth` (correct answer) and `shortcuts`.
* `prompts/closed`, `prompts/code`: the question files exactly as the models received them.
* `manifest.json`: the seed, the number of items, the contents and the SHA-256 checksum of every question file.

`data/numbers` and `data/extended` have the same structure. In `data/numbers/answer_key.csv` the column
`code_b` holds the value of the second program.

## `data/pool.jsonl` (6,856 random lattices)

`b`, `j`: struts and nodes per cell. `maxwell`: `b - 3j + 3`. `mechanisms`, `selfstress`,
`soft_strains`: mechanisms, states of self-stress and free macroscopic strains. `stretching`: true if
the lattice is rigid under every strain. `exponent`: density exponent along x, y and z. `networks`,
`symmetry`: as in the questions. `z_mean`, `z_min`, `z_max`: struts per node. `b_drawn`, `j_drawn`,
`parts_drawn`, `drawing_symmetry`: the same counts for the drawing. `length`: total strut length per
cell in cell edges. `E1pct`: Young's modulus along x, y and z at 1 % density, divided by that of the solid.

## `data/responses`

One folder per model. `closed/<question file>.txt` is the untouched reply, `closed/<question file>.again.txt`
the reply to the second request for a lattice that the first reply had left out, and `.json` the facts
about the run. For GPT-6.3, which was tested by hand in ChatGPT, these facts are the name of the model and the
level as they were noted at the screen, whether the use of a tool was noticed, and the time at which the answer
was stored; `collected_records.jsonl` holds the same answers as they came from the collection page. The
backslashes at the ends of the lines come from the application. `code/` holds the answers of the model's own program and, in `code/program/solve.py`,
the program itself. To run such a program again, copy it into an empty folder, put
`data/benchmark/prompts/code/A_restated_1.md` beside it under the name `lattices.md` and
`data/numbers/prompts/code/F_numbers_1.md` under the name `numbers.md`, and type `python solve.py`.
`run_log.csv` lists all runs with the tokens, the number of tool calls and the
seconds that the service reported. Empty fields mean that the service reported nothing. `saved_utc` is the time
at which an answer of GPT-6.3 was stored. `answer_saved_after_s` is given for the three runs of Sonnet on the
numerical tier, for which the service reported no time: the seconds between the moment at which the question file
was put in place and the moment at which the answer file was written, from the time stamps of the two files. It is
an upper limit for the time that the model needed.

A reply has one line per lattice: `ans` holds the answers in the order of the questions, `conf` the
probability in percent that the model gives to each answer.

## `data/results`

| File | One row is | Columns that need a word |
|---|---|---|
| `graded.csv` | one answer of one model to one question | `raw`: as written by the model; `answer`: after reading; `truth`: correct answer; `correct`: 1 or 0; `confidence`: 0 to 1; `missing`: 1 if there was no answer |
| `runs.csv` | one question file and model | `asked`, `answered_at_once`, `answered`: numbers of lattices |
| `accuracy_by_question.csv`, `accuracy_by_group.csv`, `accuracy_numbers.csv`, `accuracy_solids.csv` | a mean over lattices | `level1` to `level4`: accuracy per level; in `accuracy_numbers.csv` the condition `shortcut` is the calculation with ball joints |
| `between_models.csv` | a paired comparison of two models or baselines | `difference`: second minus first; `p_holm`: after the correction of Holm |
| `baselines.csv`, `baselines_summary.json` | one answer of a baseline | in the summary, `training` gives the number of lattices on which the trained model was trained and the core lattices whose twins in the pool were left out |
| `core_in_pool.csv` | one lattice of the pool that has the descriptor of a core lattice | `same_lattice`: 1 if a cube operation and a shift map one onto the other; `same_record`: 1 if they are stored in exactly the same way; `operation`, `shift`: how the core lattice is mapped onto the pool lattice |
| `baseline_sensitivity.csv` | one fit of the trained model | `training`: `all`, `without core` (used in the paper) or `without eleven` (eleven other lattices left out at random); `right`: right answers of 324; `right_in_pool`: of the 120 on the ten core lattices that occur in the pool; `right_others`: of the 204 on the others; then the right answers per question (of 27) |
| `file_sensitivity.csv` | the main result without one of the five question files | `left_out`: the file; `accuracy`: accuracy on the remaining lattices; `accuracy_of_the_file`: accuracy on the file itself |
| `numbers.csv` | one answer to a numerical question | `value`: answer; `exact`: correct value; `ratio`: answer divided by correct value |
| `procedures.csv` | the weight of one procedure | `weight`: share of the answers that the procedure explains |
| `procedures_background.csv` | the same weight if the assumed chance level is halved or doubled | `factor`: 0.5 or 2 |
| `shortcut_conflicts.csv` | one shortcut and question | `conflict_n`: questions in which the shortcut is wrong; `conflict`: accuracy there |
| `wrong_answers.csv` | one question | `equal_to_a_shortcut`: wrong answers that equal a stored shortcut |
| `invariance.csv`, `invariance_by_level.csv` | one change of the description | `accuracy_first`, `accuracy_second`: before and after; `same_answer`: share of identical answers |
| `orbits.csv` | one lattice and question in three readings | `right`: how many of the three answers are right |
| `naming.csv` | the test with the false name | `name_would_be_wrong`: questions for which the named lattice has another answer; `followed_name`: answers equal to that other answer |
| `calibration.csv`, `calibration_by_question.csv` | a group of answers with similar confidence | `n`: number of answers |
| `coherence.csv` | one description | `broken`: 1 if the answers contradict each other; the last six columns hold 1 for a check that is passed and 0 for one that is broken |
| `size_effect.csv` | a point of the fitted curve or one lattice | `fitted`, `observed` |
| `code_effect.csv` | one question without and with code | |
| `rule_study.csv`, `rule_study_summary.json`, `pool_table.csv` | a counting rule, and one lattice of the pool | `tp`, `fp`, `fn`, `tn`: true and false positives and negatives |
| `common_cells.csv` | one of eight common unit cells | `count_drawn`: struts minus three times nodes plus six in the drawing |
| `pilot.csv` | one model and effort in the pilot | |
| `validation.json` | | agreement of Code A and Code B on the extended set, differences of the two beam theories, and comparison with closed formulas |
| `summary.json` | | all numbers that are quoted in the paper |
