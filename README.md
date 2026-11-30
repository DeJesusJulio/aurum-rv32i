# aurum-rv32i

RV32I RISC-V CPU in SystemVerilog, verified with cocotb against a Python golden model.

## About
This is a personal learning project. I'm designing a 32-bit RISC-V processor from scratch in
SystemVerilog: ALU, register file, decoder, control, and memory. It starts as a single-cycle
core and then becomes a 5-stage pipeline with forwarding and hazard detection.

To prove it works, I'm building a Python/cocotb verification environment: a golden reference
model checks every instruction the CPU executes across thousands of randomized programs,
and the core runs the official RISC-V test suite in GitHub Actions CI.

Most of this project is about learning the fundamentals and figuring things out myself,
so all of the design and test code here is written by me.

## Main reference
**Digital Design and Computer Architecture: RISC-V Edition**
Sarah L. Harris and David Harris, Morgan Kaufmann (Elsevier), 2022.

Most of my design and learning material comes from this book, especially:
- Ch. 4: Hardware description languages (SystemVerilog)
- Ch. 5: Digital building blocks (ALU, register files, memory)
- Ch. 6: The RISC-V architecture and machine language
- Ch. 7: Single-cycle and pipelined processor microarchitecture
