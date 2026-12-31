// -----------------------------------------------------------------------------
// Module : digital_controller
// Logic  : output_y = (~reset) & enable & input_a & input_b
// Reset  : active-high (reset = 1 forces output_y = 0)
// Type   : purely combinational, synthesizable
// -----------------------------------------------------------------------------
`timescale 1ns/1ps

module digital_controller (
    input  wire reset,     // active-high reset
    input  wire enable,    // enable control
    input  wire input_a,   // data input A
    input  wire input_b,   // data input B
    output wire output_y   // controller output
);

    assign output_y = (~reset) & enable & input_a & input_b;

endmodule
