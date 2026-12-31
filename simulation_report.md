# Task 04 – Simulation Report

## 1. Project Overview
Project Name: Digital Controller (Simulated)

This project documents the timing behaviour and simulation results of a combinational digital controller using Verilog HDL.

## 2. Tools Used
- Icarus Verilog 13.0
- Visual Studio Code
- Verilog HDL
- VCD waveform output

## 3. Timing Assumptions
- Timescale: 1ns/1ps
- Each test case uses a delay of 10 ns.
- No clock signal is used because the controller is combinational.
- The testbench applies input values and checks the output after 10 ns.
- Total simulation duration: 190 ns.

## 4. Simulation Procedure
1. Apply all 16 possible input combinations.
2. Calculate the expected output independently.
3. Compare expected and observed outputs.
4. Execute three additional validation cases.
5. Generate the waveform file named digital_controller.vcd.

## 5. Validation Results

| Test Case | Expected | Observed | Result |
|---|---:|---:|---|
| V1 Reset overrides | 0 | 0 | PASS |
| V2 Normal operation | 1 | 1 | PASS |
| V3 Enable low blocks | 0 | 0 | PASS |

## 6. Simulation Summary
- Exhaustive test cases: 16
- Additional validation cases: 3
- Total checks: 19
- Failed checks: 0
- Overall result: ALL TESTS PASSED

## 7. Waveform Evidence
The testbench generates digital_controller.vcd using $dumpfile and $dumpvars.

The VCD file records the changes in reset, enable, input_a, input_b and output_y during simulation.

## 8. Limitations
- This is a simulation-based learning project.
- No physical hardware testing was performed.
- No real hardware propagation delay measurement was performed.
- No physical timing signoff or timing closure is claimed.

## 9. Conclusion
The digital controller successfully passed all 19 simulation checks. The simulation results and waveform data document the expected combinational behaviour under the defined test conditions.