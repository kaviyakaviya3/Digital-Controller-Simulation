#!/usr/bin/env python3
"""
Digital Controller Simulation - validation runner.

What it does (in order):
  1. Verifies the original input files are unchanged (SHA-256).
  2. Builds output/truth-table.csv from input/practice-data.csv.
  3. Runs 5 validation tests against the Boolean model
        Y = (NOT reset) AND enable AND input_a AND input_b
  4. Writes validation/validation-results.csv (template format) and
     validation/validation-log.txt (evidence).

Run from anywhere:  python validation/run_validation.py
Needs only Python 3.8+ (standard library).
All data used is synthetic / fictional practice data.
"""
import csv
import hashlib
import platform
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT, OUTPUT, VAL = ROOT / "input", ROOT / "output", ROOT / "validation"
INPUT_FIELDS = ["reset", "enable", "input_a", "input_b"]
LOG = []


def log(line=""):
    LOG.append(line)
    print(line)


# ---------------------------------------------------------------- the design under test
def check_inputs(row):
    """Return 'OK' or an error code. Missing values are NEVER silently replaced."""
    for f in INPUT_FIELDS:
        v = row.get(f)
        if v is None or v.strip() == "":
            return "ERROR_MISSING_INPUT"
    for f in INPUT_FIELDS:
        if row[f] not in ("0", "1"):
            return "ERROR_INVALID_VALUE"
    return "OK"


def controller(row):
    """Boolean model: Y = (NOT reset) AND enable AND input_a AND input_b."""
    status = check_inputs(row)
    if status != "OK":
        return status
    r, e, a, b = (int(row[f]) for f in INPUT_FIELDS)
    return str(int((not r) and e and a and b))


# ---------------------------------------------------------------- helpers
def read_csv(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fmt_in(row):
    return ", ".join(f"{f}={row[f]!r}" for f in INPUT_FIELDS)


# ---------------------------------------------------------------- step 0: header
log("DIGITAL CONTROLLER SIMULATION - VALIDATION LOG")
log(f"Run time : {datetime.now().isoformat(timespec='seconds')}")
log(f"Python   : {sys.version.split()[0]} on {platform.system()} {platform.release()}")
log("Data     : synthetic / fictional practice data only")
log("=" * 70)

# ---------------------------------------------------------------- step 1: input integrity
log("[1] INPUT INTEGRITY (originals must be unchanged)")
integrity_ok = True
for line in (INPUT / "SHA256SUMS.txt").read_text().splitlines():
    expected_hash, rel = line.split(None, 1)
    rel = rel.strip()
    actual = sha256(INPUT / rel)
    ok = actual == expected_hash
    integrity_ok &= ok
    log(f"    {'OK ' if ok else 'BAD'} {rel}")
log(f"    Result: {'all originals unchanged' if integrity_ok else 'ORIGINAL FILE CHANGED!'}")
log()

# ---------------------------------------------------------------- step 2: truth table
practice = read_csv(INPUT / "practice-data.csv")
tt_path = OUTPUT / "truth-table.csv"
with open(tt_path, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["row", "case_id", "reset", "enable", "input_a", "input_b", "output_Y", "minterm_product"])
    for i, r in enumerate(practice):
        w.writerow([i, r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"],
                    r["expected_output"], "reset'.enable.input_a.input_b" if r["expected_output"] == "1" else ""])
log(f"[2] TRUTH TABLE written: {tt_path.relative_to(ROOT)} ({len(practice)} rows)")
log()

# ---------------------------------------------------------------- step 3: tests
by_id = {r["case_id"]: r for r in practice}
syn = {r["case_id"]: r for r in read_csv(VAL / "synthetic-inputs.csv")}
results = []  # (test_id, test_case, expected, observed, pass_fail, evidence)


def record(tid, name, expected, observed, evidence):
    status = "PASS" if expected == observed else "FAIL"
    results.append([tid, name, expected, observed, status, evidence])
    log(f"    Expected : {expected}")
    log(f"    Observed : {observed}")
    log(f"    Status   : {status}")
    log()


log("[3] VALIDATION TESTS")

# T01 normal case: practice case T08 (the only row whose output is 1)
row = by_id["T08"]
log(f"T01 Normal input   | practice-data.csv case T08 | {fmt_in(row)}")
exp = f"output={row['expected_output']}"
obs = f"output={controller(row)}"
record("T01", "Normal input", exp, obs,
       "input/practice-data.csv case T08; validation/validation-log.txt section T01")

# T02 missing input (synthetic)
row = syn["SYN-M01"]
log(f"T02 Missing input  | synthetic SYN-M01          | {fmt_in(row)}")
exp = row["expected_result"]
obs = controller(row)
record("T02", "Missing or empty input", exp, obs,
       "validation/synthetic-inputs.csv SYN-M01 (synthetic); validation/validation-log.txt section T02")

# T03 constraint violation (synthetic)
row = syn["SYN-V01"]
log(f"T03 Constraint     | synthetic SYN-V01          | {fmt_in(row)}")
exp = row["expected_result"]
obs = controller(row)
record("T03", "Constraint violation", exp, obs,
       "validation/synthetic-inputs.csv SYN-V01 (synthetic); validation/validation-log.txt section T03")

# T04 full regression over all 16 practice rows
log("T04 Full truth table | all 16 rows of practice-data.csv")
mismatch = []
for r in practice:
    got = controller(r)
    ok = got == r["expected_output"]
    log(f"    {r['case_id']}: {fmt_in(r)} -> expected {r['expected_output']}, observed {got}  {'OK' if ok else 'MISMATCH'}")
    if not ok:
        mismatch.append(r["case_id"])
n = len(practice)
exp = f"{n}/{n} rows equal expected_output"
obs = f"{n - len(mismatch)}/{n} rows equal expected_output" + (f" (mismatch: {', '.join(mismatch)})" if mismatch else "")
record("T04", "Full truth table regression", exp, obs,
       "input/practice-data.csv all rows; validation/validation-log.txt section T04")

# T05 reset priority: same data inputs, reset 1 vs 0
r_on, r_off = by_id["T16"], by_id["T08"]
log("T05 Reset priority | practice T16 (reset=1) vs T08 (reset=0), enable=a=b=1")
exp = f"reset=1 -> {r_on['expected_output']}; reset=0 -> {r_off['expected_output']}"
obs = f"reset=1 -> {controller(r_on)}; reset=0 -> {controller(r_off)}"
record("T05", "Reset priority over enable", exp, obs,
       "input/practice-data.csv cases T16 and T08; validation/validation-log.txt section T05")

# ---------------------------------------------------------------- step 4: outputs
res_path = VAL / "validation-results.csv"
with open(res_path, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    w.writerows(results)

passed = sum(1 for r in results if r[4] == "PASS")
log("=" * 70)
log(f"SUMMARY: {passed}/{len(results)} tests PASS; input integrity {'OK' if integrity_ok else 'FAILED'}")
log(f"Results file: {res_path.relative_to(ROOT)}")
(VAL / "validation-log.txt").write_text("\n".join(LOG) + "\n")
sys.exit(0 if passed == len(results) and integrity_ok else 1)
