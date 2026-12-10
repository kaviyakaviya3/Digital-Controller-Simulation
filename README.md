# Digital Controller Simulation – Specify Logic

VLSI Design Internship · Curriculum V2 · Task 01 (Project-Based Learning)

All data in this project is **synthetic / fictional practice data**. No real accounts, credentials or personal records are used.

## 1. Goal

Specify the logic of a small simulated digital controller: write the **truth table** and the **clock/reset assumptions**, and show validation evidence.

## 2. Result in one look

| Item | Result |
|---|---|
| Inputs | `reset`, `enable`, `input_a`, `input_b` (1 bit each) |
| Output | `Y` (`expected_output`), 1 bit |
| Boolean expression | `Y = reset' · enable · input_a · input_b` |
| Reset | Active-high, highest priority (`reset=1` → `Y=0`) |
| Clock | None supplied. Specified as combinational; clocked behaviour is an assumption |
| Validation | 5 tests, all PASS in the recorded run (see `validation/validation-log.txt`) |

## 3. Folder structure

```
Digital-Controller-Simulation/
├── README.md                          ← this file
├── input/                             ← ORIGINAL files (never edited)
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── validation-template.csv
│   ├── SHA256SUMS.txt                 ← proves the originals are unchanged
│   └── reference-docs/                ← Task Brief, Learning Guide, Submission Checklist (PDF)
├── output/                            ← working outputs
│   ├── truth-table.csv                ← MAIN DELIVERABLE
│   └── practice-data-working-copy.csv
├── validation/
│   ├── run_validation.py              ← test runner
│   ├── synthetic-inputs.csv           ← SYNTHETIC missing/invalid test rows
│   ├── validation-results.csv         ← filled validation template
│   └── validation-log.txt             ← evidence (observed results)
└── documentation/
    ├── controller-logic.md            ← logic, truth table, Boolean expression, clock/reset
    ├── assumptions.md                 ← documented vs assumed, ambiguities, limitations
    ├── change-log.md                  ← original-to-output workflow
    ├── quality-review.md              ← Submission Checklist review
    └── github-upload-guide.md
```

## 4. Tools

- Plain CSV files (open in Excel, Google Sheets or any text editor).
- Python 3.8+ (standard library only; no installs needed).
- Markdown for documents.

## 5. Workflow (original → output)

1. `input/practice-data.csv` is kept untouched; its SHA-256 hash is stored in `input/SHA256SUMS.txt`.
2. The data was analysed: 16 rows, all 16 input combinations present, output is 1 only in case T08.
3. The logic was derived from the data (not invented) → `documentation/controller-logic.md`.
4. `run_validation.py` verifies the originals, writes `output/truth-table.csv`, runs the tests, and writes `validation/validation-results.csv` and `validation/validation-log.txt`.

## 6. How to reproduce

```
cd Digital-Controller-Simulation
python validation/run_validation.py
```

(Use `python3` on macOS/Linux.) Expected ending: `SUMMARY: 5/5 tests PASS; input integrity OK`.

Running it overwrites `output/truth-table.csv`, `validation/validation-results.csv` and `validation/validation-log.txt` with your own run's results.

## 7. Validation summary

| Test | Case | Input source | Expected | Result |
|---|---|---|---|---|
| T01 | Normal input | practice-data case T08 | output=1 | see `validation-results.csv` |
| T02 | Missing input | synthetic SYN-M01 (`input_b` empty) | ERROR_MISSING_INPUT | see `validation-results.csv` |
| T03 | Constraint violation | synthetic SYN-V01 (`input_a=2`) | ERROR_INVALID_VALUE | see `validation-results.csv` |
| T04 | Full truth table | all 16 practice rows | 16/16 match | see `validation-results.csv` |
| T05 | Reset priority | practice T16 vs T08 | reset=1 → 0; reset=0 → 1 | see `validation-results.csv` |

PASS/FAIL values are written by the script from observed results; they are not typed by hand.

## 8. Assumptions and limitations (short)

- No clock is supplied → logic specified as combinational; any clocked version assumes one ideal rising-edge clock and synchronous reset.
- Valid input values are only `0` and `1`.
- Missing/invalid inputs are rejected with an error code, never silently replaced. The error code names are my own convention.
- Validation uses a Python model, not an HDL simulator. Timing is out of scope.

Full details: `documentation/assumptions.md`.
