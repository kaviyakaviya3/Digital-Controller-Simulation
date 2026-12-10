# Original-to-Output Workflow and Change Log

## Workflow

```
input/practice-data.csv  (original, never edited, hash-checked)
        │  copy
        ▼
output/practice-data-working-copy.csv   (identical copy for working)
        │  validation/run_validation.py reads the ORIGINAL
        ▼
output/truth-table.csv                  (working output: adds row number + minterm column)
validation/validation-results.csv       (filled template)
validation/validation-log.txt           (evidence)
```

## Changes made to the data

| File | Change | Reason |
|---|---|---|
| `input/*` | **None** | Originals must be preserved. SHA-256 in `input/SHA256SUMS.txt` |
| `output/practice-data-working-copy.csv` | None (byte-identical copy) | Learning Guide asks for a separate working copy |
| `output/truth-table.csv` | Added `row` and `minterm_product` columns; same 16 input/output values | Readable truth table |
| `input/reference-docs/learning-guide.pdf` | File renamed only (upload name was `learning-guide__1_.pdf`); content hash identical | Cleaner name |

No missing values were found in `practice-data.csv`, so none were replaced.
Synthetic test rows live only in `validation/synthetic-inputs.csv`.
