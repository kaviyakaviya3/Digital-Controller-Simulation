// -----------------------------------------------------------------------------
// Testbench : tb_digital_controller
// Part 1    : exhaustive test of all 16 input combinations
// Part 2    : three named validation cases (expected vs observed)
// -----------------------------------------------------------------------------
`timescale 1ns/1ps

module tb_digital_controller;

    reg  reset, enable, input_a, input_b;
    wire output_y;

    reg  expected_y;
    integer i;
    integer errors;
    integer total;

    // Device under test
    digital_controller dut (
        .reset   (reset),
        .enable  (enable),
        .input_a (input_a),
        .input_b (input_b),
        .output_y(output_y)
    );

    // Compare observed output with expected value and report
    task check;
        input        exp;
        input [8*28-1:0] label;
        begin
            total = total + 1;
            if (output_y === exp)
                $display("PASS | %0s | reset=%b enable=%b a=%b b=%b | expected=%b observed=%b",
                         label, reset, enable, input_a, input_b, exp, output_y);
            else begin
                errors = errors + 1;
                $display("FAIL | %0s | reset=%b enable=%b a=%b b=%b | expected=%b observed=%b",
                         label, reset, enable, input_a, input_b, exp, output_y);
            end
        end
    endtask

    initial begin
        $dumpfile("digital_controller.vcd");
        $dumpvars(0, tb_digital_controller);

        errors = 0;
        total  = 0;

        // ---------------- Part 1: all 16 combinations ----------------
        $display("=== Part 1: Exhaustive test (16 combinations) ===");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            // Expected value written independently of the DUT expression
            if (reset == 1'b0 && enable == 1'b1 && input_a == 1'b1 && input_b == 1'b1)
                expected_y = 1'b1;
            else
                expected_y = 1'b0;
            #10;
            check(expected_y, "exhaustive");
        end

        // ---------------- Part 2: validation cases ----------------
        $display("=== Part 2: Validation cases ===");

        // V1: reset overrides everything -> output must be 0
        {reset, enable, input_a, input_b} = 4'b1111; #10;
        check(1'b0, "V1 reset overrides");

        // V2: normal operation, all conditions met -> output must be 1
        {reset, enable, input_a, input_b} = 4'b0111; #10;
        check(1'b1, "V2 normal operation");

        // V3: enable low blocks output -> output must be 0
        {reset, enable, input_a, input_b} = 4'b0011; #10;
        check(1'b0, "V3 enable low blocks");

        // ---------------- Summary ----------------
        $display("=== Summary: %0d checks, %0d failed ===", total, errors);
        if (errors == 0) $display("RESULT: ALL TESTS PASSED");
        else             $display("RESULT: TESTS FAILED");

        $finish;
    end

endmodule
