// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

(MAIN)
    @KBD
    D=M
    @WHITE
    D;JEQ
    @BLACK
    0;JMP

(WHITE)
    @color
    M=0
    @FILL
    0;JMP

(BLACK)
    @color
    M=-1
    @FILL
    0;JMP

(FILL)
    @SCREEN
    D=A
    @addr
    M=D

(FILL_LOOP)
    @addr
    D=M
    @KBD
    D=D-A
    @MAIN
    D;JEQ

    @color
    D=M
    @addr
    A=M
    M=D

    @addr
    M=M+1

    @FILL_LOOP
    0;JMP


