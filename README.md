# Digital Controller (Simulated) — Verilog HDL

## 1. Project Overview

This project implements a small synthesizable combinational digital controller using Verilog HDL.

The project is based on a fictional practice dataset provided as part of a VLSI Design Internship learning task.

This is a simulation and learning exercise. It is not a real client project or a production hardware controller.

## 2. Project Objectives

- Implement a digital controller using synthesizable Verilog.
- Create and simulate a Verilog testbench.
- Compare expected and observed outputs.
- Validate the supplied practice data.
- Document assumptions, design decisions, and limitations.

## 3. Source Inputs

The project uses the following supplied practice files:

- `practice-data-original.csv` — Original 16-row practice input.
- `data-dictionary.csv` — Definitions of the input fields.
- `validation-template-original.csv` — Original blank validation template.

All records are synthetic practice data.

The input fields are:

- `case_id`
- `reset`
- `enable`
- `input_a`
- `input_b`
- `expected_output`

No physical units are specified.

## 4. Design and Logic

The controller uses four one-bit input signals:

- `reset`
- `enable`
- `input_a`
- `input_b`

The output is HIGH only when reset is inactive and all other input signals are HIGH.

**Boolean Expression:**

`output_y = (~reset) & enable & input_a & input_b`

**Reset behavior:** Active-high reset. When `reset = 1`, the output is forced to 0.

**Logic type:** Combinational logic. No clock or stored state is used because sequential behavior is not specified in the task brief.

## 5. Project Files

| File | Description |
|---|---|
| `digital_controller.v` | Synthesizable Verilog module |
| `tb_digital_controller.v` | Verilog testbench |
| `validate_data.py` | Python input validation script |
| `validation-results.csv` | Python validation results |
| `validation-evidence.txt` | Validation evidence log |
| `practice-data-original.csv` | Original practice input |
| `practice-data-working-copy.csv` | Separate working copy |
| `data-dictionary.csv` | Input field definitions |
| `validation-template-original.csv` | Original blank template |
| `truth-table.csv` | Controller truth table |
| `digital_controller.vcd` | Simulation waveform output |
| `simulation-result.png` | Simulation screenshot |

## 6. Tools and Technologies

- Verilog HDL
- Icarus Verilog 13.0
- Python 3
- Visual Studio Code
- CSV files
- GitHub

## 7. How to Run the Project

### A. Python Data Validation

Install Python 3 and run:

```bash
python3 validate_data.py
```

The script checks the supplied input records and additional invalid-input cases.

It generates or updates:

`validation-results.csv`

### B. Verilog HDL Simulation

Install Icarus Verilog and run the following commands from the project root folder:

```bash
iverilog -g2012 -o controller_test digital_controller.v tb_digital_controller.v
```

Then execute:

```bash
vvp controller_test
```

The testbench checks the controller output against the expected output.

## 8. Validation Results

### A. Python Input Validation

- Total checks: 18
- Passed: 18
- Failed: 0

Validation cases include:

- 16 supplied practice input records.
- Missing input case: `EDGE_MISSING`.
- Out-of-range input case: `EDGE_RANGE`.

Both invalid-input cases are expected to be rejected.

### B. Verilog HDL Simulation

The HDL testbench was executed using Icarus Verilog.

**Simulation summary:**

- Exhaustive input combinations: 16
- Additional validation cases: 3
- Total checks: 19
- Passed: 19
- Failed: 0

**Final Result: ALL TESTS PASSED**

### C. Additional HDL Validation Cases

| Test ID | Test Case | Expected | Observed | Result |
|---|---|---:|---:|---|
| V1 | Reset overrides | 0 | 0 | PASS |
| V2 | Normal operation | 1 | 1 | PASS |
| V3 | Enable low blocks | 0 | 0 | PASS |

## 9. Simulation Evidence

The simulation result screenshot and supporting files are included in the repository.

- `simulation-result.png`
- `validation-evidence.txt`
- `validation-results.csv`
- `digital_controller.vcd`

The HDL simulation result confirms 19 successful checks with zero failures.

## 10. Assumptions and Design Decisions

1. All controller inputs are one-bit binary signals.
2. Only 0 and 1 are valid input values.
3. Reset is interpreted as active-high.
4. The output is asserted only when reset is inactive and enable, input_a, and input_b are all HIGH.
5. Missing or out-of-range CSV values are rejected by the Python validation script.
6. The design is combinational because the task brief does not specify clocked behavior.

## 11. Limitations

- This project is a simulation and learning exercise.
- No physical hardware implementation or testing was performed.
- Timing, clock frequency, latency, electrical characteristics, and physical interface requirements are not defined.
- Reset polarity and combinational behavior are documented design assumptions.
- The results demonstrate simulation and input validation, not real hardware performance.

## 12. Conclusion

The Digital Controller project was implemented using synthesizable Verilog HDL and verified using a Verilog testbench.

Python input validation completed with 18 successful checks and zero failures.

Icarus Verilog simulation completed with 19 successful checks and zero failures.

The project includes source files, testbench, validation results, simulation evidence, and documentation.

![Simulation Result](https://github.com/kaviyakaviya3/Digital-Controller-Simulation/raw/main/simulation-result.png)
simulation_report.md — Task 04 simulation report documenting timing assumptions, validation results, waveform evidence, and limitations.

**Project Status: Simulation Completed Successfully.**
