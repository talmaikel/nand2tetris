# Nand2Tetris — Full Computer Implementation

> Building a modern computer from first principles — from NAND gates to a functioning operating system.

This repository contains my complete implementation of the [Nand2Tetris](https://www.nand2tetris.org/) course (also known as *The Elements of Computing Systems* by Nisan & Schocken).  
All 12 projects completed.

---

## What is Nand2Tetris?

Nand2Tetris is a project-based course where you build a fully functional general-purpose computer — from scratch. Starting with a single NAND gate, you progressively construct every layer of abstraction:

```
NAND gate → Boolean logic → ALU → CPU → RAM → Computer
    → Assembler → VM Translator → Compiler → Operating System
```

---

## Projects Overview

| # | Project | Description | Language |
|---|---------|-------------|----------|
| 01 | Boolean Logic | Built 15 elementary logic gates (And, Or, Mux, DMux...) | HDL |
| 02 | Boolean Arithmetic | Adders, incrementer, and a full 16-bit ALU | HDL |
| 03 | Sequential Logic | Registers, RAM units (8 → 16K), Program Counter | HDL |
| 04 | Machine Language | Assembly programs: Mult & Fill (screen I/O) | Assembly |
| 05 | Computer Architecture | CPU, Memory chip, and full Hack computer | HDL |
| 06 | Assembler | Two-pass assembler translating Hack assembly to binary | Python |
| 07 | VM I: Stack Arithmetic | VM translator — arithmetic and memory access commands | Python |
| 08 | VM II: Program Control | Branching, function calls, and call stack protocol | Python |
| 09 | High-Level Language | Application written in Jack (Nand2Tetris OOP language) | Jack |
| 10 | Compiler I: Syntax Analysis | Tokenizer and parser for the Jack language | Python |
| 11 | Compiler II: Code Generation | Full Jack-to-VM compiler with symbol table | Python |
| 12 | Operating System | Jack OS stdlib: Memory, Math, String, Screen, Output, Keyboard | Jack |

---

## Key Implementations

### Assembler (Project 6)
A two-pass assembler written in Python that translates symbolic Hack assembly language into 16-bit binary machine code.
- First pass: scans for label declarations and builds a symbol table
- Second pass: resolves symbols and translates instructions to binary
- Handles A-instructions, C-instructions, labels, and variable allocation

### VM Translator (Projects 7–8)
Translates a stack-based intermediate bytecode language into Hack assembly.
- Supports all 8 memory segments: local, argument, this, that, constant, static, pointer, temp
- Implements full function call protocol with return addresses and saved frames
- Handles recursive function calls via the runtime stack

### Jack Compiler (Projects 10–11)
A two-stage compiler for the Jack object-oriented language.
- Tokenizer: lexical analysis of Jack source files
- Parser: builds a parse tree using recursive descent
- Code generator: produces VM bytecode with symbol table management for class/subroutine scopes

---

## Skills Demonstrated

- **Hardware design** — HDL, digital logic, CPU architecture
- **Low-level programming** — Assembly, binary arithmetic, memory management
- **Software engineering** — Python, OOP, compiler design, parsing
- **Systems thinking** — Understanding every layer from transistors to applications

---

## How to Run

Each project folder contains the relevant source files. To test:
- **HDL projects (1–5):** Load `.hdl` files in the [Hardware Simulator](https://www.nand2tetris.org/software)
- **Assembly (project 4):** Load `.asm` files in the CPU Emulator
- **Python projects (6–8, 10–11):** Run `python assembler.py <file>` / `python vmtranslator.py <file>` etc.
- **Jack projects (9, 12):** Compile with the Jack Compiler and run on the VM Emulator

---

## Course Info

- **Course:** [Nand2Tetris](https://www.nand2tetris.org/) (also on Coursera as *Build a Modern Computer from First Principles*)
- **Authors:** Noam Nisan & Shimon Schocken
- **Status:** ✅ Fully completed (all 12 projects)
