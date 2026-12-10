# Quality Review – Submission Checklist

Review date: 2026-12-10. Status key: ✅ done and checked · ⏳ needs action by you.

## Required submission
| Checklist item | Status | Where / how checked |
|---|---|---|
| Truth table | ✅ | `output/truth-table.csv` (16 rows), copy in `documentation/controller-logic.md` |
| Working files open; input and output files identifiable | ✅ | All CSVs opened and parsed by script; folders `input/` vs `output/` |
| README/report describes tools, steps, assumptions, limitations | ✅ | `README.md` §4, §5, §8; `documentation/assumptions.md` |

## Task-specific verification
| Checklist item | Status | Where / how checked |
|---|---|---|
| Demonstrates truth table and clock/reset assumptions | ✅ | `controller-logic.md` §3, §5, §6; `assumptions.md` A2–A6 |
| Required output present: Truth table | ✅ | `output/truth-table.csv` |
| ≥3 validation cases with expected, observed, evidence | ✅ | 5 tests in `validation/validation-results.csv`; log in `validation/validation-log.txt` |
| Inputs, assumptions, setup, limitations documented for reproduction | ✅ | `README.md` §6, `assumptions.md`, `change-log.md` |

## Submission hygiene
| Checklist item | Status | Where / how checked |
|---|---|---|
| No passwords, API keys, real records, confidential files | ✅ | Text scan of all csv/py/md/txt files: only generic guidance wording found, no actual secrets. PDFs are the supplied internship documents |
| Repository or shared links work and contain deliverables | ⏳ | Cannot be checked until you upload. Follow `github-upload-guide.md` "After uploading – check" |
| Screenshots/test logs readable; sample data labelled synthetic | ✅ | Log is plain text; synthetic rows labelled `SYN-` with "SYNTHETIC" in description. Optional: add a screenshot of your terminal run |

## Before submitting
| Item | Status |
|---|---|
| No test marked PASS without observed evidence | ✅ PASS/FAIL is computed by the script from observed output |
| Task Brief deliverables: truth table, validation evidence, README, original-to-output workflow | ✅ |

## Issues found and corrected during review
1. Test IDs T01–T03 clash with practice-data case IDs T01–T16 → documented as separate namespaces (assumption A12).
2. Learning guide upload name `learning-guide__1_.pdf` → renamed, hash unchanged (`change-log.md`).
3. Clock/reset not defined in the files → documented as assumptions and flagged for mentor confirmation.

## Remaining actions for you
1. Re-run `python validation/run_validation.py` on your computer so the log is your own run.
2. Confirm clock/reset ambiguities with your mentor (assumptions.md §D items 1, 2, 4).
3. Upload to GitHub and check the link.
