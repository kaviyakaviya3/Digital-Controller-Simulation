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
- Document assumptions, design decisions, timing behaviour, and limitations.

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

```verilog
output_y = (~reset) & enable & input_a & input_b
```

- Reset behavior: Active-high reset. When `reset = 1`, the output is forced to 0.
- Logic type: Combinational logic.
- No clock or stored state is used because sequential behavior is not specified in the task brief.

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
| `simulation_report.md` | Task 04 simulation report documenting timing assumptions, validation results, waveform evidence, and limitations |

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

The testbench checks the controller output against the expected output and generates a VCD waveform file.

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

## 9. Task 04 — Timing and Simulation Report

Task 04 documents the timing assumptions and simulation results of the digital controller.
![Simulation Result](simulation-result.png)

### Timing Assumptions

- Timescale: `1ns/1ps`
- Each test case uses a delay of 10 ns.
- No clock signal is used because the controller is combinational.
- The testbench applies input values and checks the output after 10 ns.
- Total simulation duration: 190 ns.

### Simulation Procedure

1. Apply all 16 possible input combinations.
2. Calculate the expected output independently.
3. Compare expected and observed outputs.
4. Execute three additional validation cases.
5. Generate the waveform file named `digital_controller.vcd`.

### Simulation Summary

- Exhaustive test cases: 16
- Additional validation cases: 3
- Total checks: 19
- Failed checks: 0
- Overall result: ALL TESTS PASSED

### Waveform Evidence

The testbench generates `digital_controller.vcd` using `$dumpfile` and `$dumpvars`.

The VCD file records changes in `reset`, `enable`, `input_a`, `input_b`, and `output_y` during simulation.

For the complete Task 04 report, see:

`simulation_report.md`

## 10. Assumptions and Design Decisions

- All controller inputs are one-bit binary signals.
- Only 0 and 1 are valid input values.
- Reset is interpreted as active-high.
- The output is asserted only when reset is inactive and `enable`, `input_a`, and `input_b` are all HIGH.
- Missing or out-of-range CSV values are rejected by the Python validation script.
- The design is combinational because the task brief does not specify clocked behavior.
- The 10 ns testbench delay is a simulation checking interval, not a measured hardware propagation delay.

## 11. Limitations

- This project is a simulation and learning exercise.
- No physical hardware implementation or testing was performed.
- No real hardware propagation delay measurement was performed.
- No physical timing signoff or timing closure is claimed.
- Clock frequency, latency, electrical characteristics, and physical interface requirements are not defined.
- Reset polarity and combinational behavior are documented design assumptions.
- The results demonstrate simulation and input validation, not real hardware performance.

## 12. Conclusion

The Digital Controller project was implemented using synthesizable Verilog HDL and verified using a Verilog testbench.

Python input validation completed with 18 successful checks and zero failures.

Icarus Verilog simulation completed with 19 successful checks and zero failures.

Task 04 documents the timing assumptions, validation results, waveform evidence, and limitations.

The project includes source files, testbench, validation results, simulation evidence, and documentation.

**Project Status: Simulation Completed Successfully.**
