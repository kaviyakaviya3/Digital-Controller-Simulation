# Controller Logic Specification

Project: Digital Controller Simulation – Specify Logic
All data is synthetic / fictional practice data.

Labels used in this file:
- **[DOCUMENTED]** – stated in the internship files.
- **[DERIVED]** – worked out from `practice-data.csv` (you can re-check it).
- **[ASSUMED]** – my choice because the files do not say. See `assumptions.md`.

---

## 1. Signals

| Signal | Direction | Width | Meaning |
|---|---|---|---|
| `reset` | input | 1 bit | Reset control. Data dictionary only says "Reset; fictional practice value" **[DOCUMENTED]** |
| `enable` | input | 1 bit | Enable control **[DOCUMENTED]** |
| `input_a` | input | 1 bit | Data input a **[DOCUMENTED]** |
| `input_b` | input | 1 bit | Data input b **[DOCUMENTED]** |
| `expected_output` → **Y** | output | 1 bit | Expected output **[DOCUMENTED]**. I call it `Y` in equations. |
| `case_id` | label only | text | Test label (T01–T16). Not a logic signal. Keep as text **[DOCUMENTED]** |

Width = 1 bit and values 0/1 only are **[DERIVED]**: every value in all 16 rows is `0` or `1`.
No units exist (these are logic levels, not physical quantities).

## 2. What the data shows [DERIVED]

- 16 records, 4 input bits → 2⁴ = 16 combinations. **Every combination appears exactly once**, so the table is complete. No "don't care" rows.
- `expected_output` is **1 in only one row: T08** (`reset=0, enable=1, input_a=1, input_b=1`).
- When `reset=1` (rows T09–T16) the output is **0 in all 8 rows**, even T16 where enable, a and b are all 1.

## 3. Truth table

(Same content as `output/truth-table.csv`.)

| Row | case_id | reset | enable | input_a | input_b | Y |
|---|---|---|---|---|---|---|
| 0 | T01 | 0 | 0 | 0 | 0 | 0 |
| 1 | T02 | 0 | 0 | 0 | 1 | 0 |
| 2 | T03 | 0 | 0 | 1 | 0 | 0 |
| 3 | T04 | 0 | 0 | 1 | 1 | 0 |
| 4 | T05 | 0 | 1 | 0 | 0 | 0 |
| 5 | T06 | 0 | 1 | 0 | 1 | 0 |
| 6 | T07 | 0 | 1 | 1 | 0 | 0 |
| **7** | **T08** | **0** | **1** | **1** | **1** | **1** |
| 8 | T09 | 1 | 0 | 0 | 0 | 0 |
| 9 | T10 | 1 | 0 | 0 | 1 | 0 |
| 10 | T11 | 1 | 0 | 1 | 0 | 0 |
| 11 | T12 | 1 | 0 | 1 | 1 | 0 |
| 12 | T13 | 1 | 1 | 0 | 0 | 0 |
| 13 | T14 | 1 | 1 | 0 | 1 | 0 |
| 14 | T15 | 1 | 1 | 1 | 0 | 0 |
| 15 | T16 | 1 | 1 | 1 | 1 | 0 |

## 4. Boolean expression [DERIVED]

Only one row has Y = 1, so there is exactly one minterm:

```
Y = reset' · enable · input_a · input_b
```

In words: **Y is 1 only when reset is 0 AND enable is 1 AND input_a is 1 AND input_b is 1.**

(`'` means NOT, `·` means AND.)

Check: the expression gives the right answer for all 16 rows (test T04 in `validation/`).

Gate view: one NOT gate on `reset`, feeding a 4-input AND gate together with `enable`, `input_a`, `input_b`.

Why it cannot be simplified further: a single minterm over 4 variables has no neighbouring 1s to combine, so all four variables are needed.

## 5. Reset behaviour and priority

- **Reset is active-high [DERIVED + ASSUMED]:** `reset=1` forces `Y=0`. The data supports this: all 8 rows with reset=1 give 0, and the only 1 appears when reset=0. (If reset=0 meant "reset active", row T08 would contradict it.)
- **Reset has priority over everything else [DERIVED]:** T16 (`reset=1`, others all 1) gives 0, but T08 (`reset=0`, others all 1) gives 1. So reset overrides enable, input_a and input_b.
- **Reset type (synchronous vs asynchronous) is NOT specified [AMBIGUITY].** A plain truth table cannot show it. See `assumptions.md` A6.

## 6. Clock assumptions

- **No clock signal exists in the data or dictionary [DOCUMENTED absence].** There is also no "previous output" column, so no memory/state can be derived.
- **Logic specified here is combinational [ASSUMED]:** Y depends only on the current values of the four inputs. `expected_output` is read as the settled value after inputs are stable.
- **If a clocked version is built later [ASSUMED]:** one ideal clock, rising-edge triggered. Y would be captured at each rising edge from the same equation. The truth table stays the same; only *when* Y updates changes. Setup/hold times, clock frequency and delays are **out of scope** (nothing is given).

## 7. What is documented vs. assumed (summary)

| Item | Status |
|---|---|
| Field names and 1-bit-looking values | Documented (names), derived (0/1 only) |
| Truth table values | Documented (supplied in `practice-data.csv`) |
| Y = reset'·enable·a·b | Derived from data |
| Reset forces output to 0 | Derived (data-supported) |
| Reset priority over enable | Derived (T08 vs T16) |
| Active-high polarity | Derived/assumed (only consistent reading) |
| Clock existence, edge, reset sync/async | **Assumed** |
| Handling of missing/invalid inputs | **Assumed** (the guide only says "do not silently replace missing values") |
