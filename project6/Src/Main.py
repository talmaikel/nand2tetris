import sys
import os
from Parser import Parser
from Code import Code
from SymbolTable import SymbolTable
from HackAssembler import HackAssembler



if __name__ == "__main__":
    
    if len(sys.argv) != 2:
        print("Usage: python Main.py <file.asm>")
    else:
        input_file = sys.argv[1]
        
        assembler = HackAssembler(input_file)
        assembler.assemble()