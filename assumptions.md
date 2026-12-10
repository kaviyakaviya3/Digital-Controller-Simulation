# Assumptions, Ambiguities and Constraints

All data is synthetic / fictional practice data.

## A. Requirements that ARE documented

| ID | Requirement | Source |
|---|---|---|
| D1 | Task: "Specify logic" – write truth table and clock/reset assumptions | Task Brief |
| D2 | Deliverable: truth table, validation evidence, short README/report, original-to-output workflow | Task Brief |
| D3 | Use `practice-data.csv`; extra inputs must be clearly labelled synthetic examples | Task Brief |
| D4 | Fields: case_id, reset, enable, input_a, input_b, expected_output; 16 records, 6 fields | Learning Guide, Data Dictionary |
| D5 | `case_id` is a synthetic identifier; preserve as text | Data Dictionary |
| D6 | All other fields are "fictional practice value" | Data Dictionary |
| D7 | Do not silently replace missing values | Learning Guide |
| D8 | Run a normal case, an empty/missing-input case, and a constraint-violation case; record expected vs observed | Learning Guide |
| D9 | At least 3 validation cases with expected, observed, evidence | Task Brief, Checklist |
| D10 | Keep original input, working output and a short explanation of changes | Learning Guide |
| D11 | No credentials, personal data, real records; local/sandbox only | All documents |
| D12 | Do not mark a test passed without observed evidence | Checklist |

## B. Conclusions derived from the data (re-checkable)

| ID | Conclusion | Evidence |
|---|---|---|
| R1 | All inputs and the output take only the values 0 and 1 | Every value in all 16 rows |
| R2 | The table is complete: all 16 input combinations appear once | Checked in `run_validation.py` / analysis |
| R3 | Y = 1 only for reset=0, enable=1, input_a=1, input_b=1 | Row T08 is the only output-1 row |
| R4 | reset=1 always gives Y=0 | Rows T09–T16 |
| R5 | Reset overrides enable and data inputs | T16 (0) vs T08 (1) |

## C. Assumptions (my choices – not stated in the files)

| ID | Assumption | Why | Risk if wrong |
|---|---|---|---|
| A1 | **Constraint:** each of reset, enable, input_a, input_b must be exactly `0` or `1` | Follows from R1; needed to define a "constraint violation" test | Low |
| A2 | **Reset is active-high** (1 = reset asserted) | Only reading consistent with the data (see controller-logic.md §5) | Low |
| A3 | **Reset has highest priority** | Derived from T08 vs T16 | Low |
| A4 | **Logic is combinational at specification level** – no stored state | No clock or previous-state column in the data | Medium: if the real design is sequential, a new spec is needed |
| A5 | **If clocked later: one ideal clock, rising edge, output updates at the edge** | Common default; not stated anywhere | Medium |
| A6 | **Reset type for a clocked version: synchronous** (takes effect at the clock edge) | Not stated; truth table is the same either way | Medium: asynchronous reset acts immediately |
| A7 | **Missing input → rejected with `ERROR_MISSING_INPUT`**; no default value is filled in | D7 forbids silent replacement; error code name is my choice | Low |
| A8 | **Invalid value (not 0/1) → rejected with `ERROR_INVALID_VALUE`** | Follows A1; error code name is my choice | Low |
| A9 | Whitespace-only value counts as empty | Safest reading of "missing" | Low |
| A10 | Output is 1 bit, named `Y` in equations | Matches `expected_output` values | Low |
| A11 | Timing (delays, setup/hold, frequency) is out of scope | Nothing is provided | Low |
| A12 | Validation test IDs T01–T05 are a **separate namespace** from practice-data case IDs T01–T16 | The template uses T01–T03 for test IDs; the data uses T01–T16 for rows | Confusion only |
| A13 | Tests T04 and T05 are extras beyond the 3 required | Extra evidence for the truth table and reset priority | None |

## D. Ambiguities in the supplied files

1. **No clock** is mentioned in the data, but the task asks for "clock/reset assumptions".
2. **Reset polarity and type** (active-high/low, sync/async) are not defined.
3. **The meaning of `enable`** is not defined beyond its name.
4. **Timing of `expected_output`** is not defined (immediate vs after a clock edge).
5. **How to treat missing or invalid inputs** is not defined (only "do not silently replace").
6. **The exact format of "Truth table"** is not defined – I used CSV plus a Markdown copy.
7. **Which tool to use** is left open – I used plain CSV and Python 3 (standard library only).

Recommended: confirm items 1, 2 and 4 with the internship mentor.

## E. Limitations

- Logic is verified against the 16 supplied rows only (which is the full input space for 4 bits).
- No HDL simulator or waveform was used; clock/reset behaviour for a clocked design is **specified, not simulated**.
- Validation was run with a Python model, not hardware or a Verilog/VHDL testbench.
- Error codes (A7, A8) are project conventions, not part of the supplied specification.
