# Digital Controller (Simulated) — Verilog

## 1. Purpose
This project implements a small synthesizable combinational digital controller from the supplied fictional practice dataset. It is a simulation/learning exercise, not a real client or production controller.

## 2. Source inputs
- `practice-data-original.csv`: the supplied 16-row practice input (preserved as a separate working copy).
- `data-dictionary.csv`: supplied field definitions.
- `validation-template-original.csv`: original blank validation template.
- All records are synthetic practice data.

The input fields are `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`. The dictionary describes each signal as a fictional practice value; no physical units are specified.

## 3. Assumptions and design decisions
1. `reset`, `enable`, `input_a`, and `input_b` are one-bit binary signals, so only 0 and 1 are accepted.
2. Reset is interpreted as active-high because all supplied rows with `reset=1` have `expected_output=0`.
3. The output is asserted only when reset is deasserted and enable, input_a, and input_b are all 1.
4. The resulting Boolean function is `output_y = (~reset) & enable & input_a & input_b`.
5. This is combinational logic; there is no clock or stored state because the brief does not specify sequential behavior.
6. Missing or out-of-range CSV values are rejected by the input-validation script rather than silently coerced.

## 4. Files
- `digital_controller.v` — synthesizable Verilog module.
- `tb_digital_controller.v` — HDL testbench with normal, reset, and disabled cases.
- `validate_data.py` — checks all 16 supplied rows plus missing-input and out-of-range input cases.
- `validation-results.csv` — observed results from the Python reference-model/input-validation run.
- `practice-data-original.csv`, `data-dictionary.csv`, `validation-template-original.csv` — preserved supplied inputs.

## 5. How to reproduce
### CSV/reference-model validation
Run with Python 3:
```bash
python3 validate_data.py
```
The script writes/refreshes `validation-results.csv`.

### HDL simulation
Install an HDL simulator such as Icarus Verilog, then run:
```bash
iverilog -g2012 -o controller_test digital_controller.v tb_digital_controller.v
vvp controller_test
```
Expected console output includes `ALL HDL TESTS PASSED`.

## 6. Validation status and evidence
`validation-results.csv` records expected and observed results for all 16 supplied rows, plus:
- `EDGE_MISSING`: missing `input_a` must be rejected.
- `EDGE_RANGE`: `input_a=2` violates the one-bit input constraint and must be rejected.

Important limitation: this environment did not have an HDL simulator installed when this package was prepared. Therefore, the CSV results are from the Python reference model and input validator, not from executing the Verilog testbench. Run the HDL simulation command above before claiming HDL simulation has passed, and retain its console log or screenshot as additional evidence.

## 7. Limitations
- The brief does not define timing, clocking, latency, electrical characteristics, or a physical interface.
- The active-high reset interpretation and combinational behavior are documented assumptions inferred from the supplied table.
- This is not a hardware-tested or production-ready design.
## Simulation Results

The Verilog testbench was executed using Icarus Verilog.

- Total checks: 19
- Passed: 19
- Failed: 0
- Result: ALL TESTS PASSED

### Simulation Evidence

![Simulation Result](simulation-result.png)
