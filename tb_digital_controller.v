`timescale 1ns/1ps
module tb_digital_controller;
    reg reset, enable, input_a, input_b;
    wire output_y;
    integer errors = 0;

    digital_controller dut (
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b),
        .output_y(output_y)
    );

    task check_case;
        input expected;
        input [8*32-1:0] label;
        begin
            #1;
            if (output_y !== expected) begin
                $display("FAIL %0s expected=%b observed=%b", label, expected, output_y);
                errors = errors + 1;
            end else begin
                $display("PASS %0s expected=%b observed=%b", label, expected, output_y);
            end
        end
    endtask

    initial begin
        // Normal enabled case: all required conditions true.
        reset=0; enable=1; input_a=1; input_b=1;
        check_case(1'b1, "normal_enabled");

        // Reset asserted: output must be forced low.
        reset=1; enable=1; input_a=1; input_b=1;
        check_case(1'b0, "reset_asserted");

        // Controller disabled: output must be low.
        reset=0; enable=0; input_a=1; input_b=1;
        check_case(1'b0, "disabled");

        if (errors == 0) $display("ALL HDL TESTS PASSED");
        else $display("HDL TESTS FAILED: %0d", errors);
        $finish;
    end
endmodule
