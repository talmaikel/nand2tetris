from Parser import Parser
from Code import Code
from SymbolTable import SymbolTable
import os
import sys


class HackAssembler:
    
    def __init__(self, input_file):
        self.input_file = input_file
        self.output_file = input_file.replace('.asm', '.hack')
        self.symbol_table = SymbolTable()
        self.code = Code()
        self.next_ram_address = 16

    def assemble(self):
        print(f"Assembling {self.input_file}...")
        
        #first pass - build symbol table
        self.first_pass()
        
        #second pass - generate machine code
        self.second_pass()
        
        print(f"Done! Output saved to {self.output_file}")

    
    def first_pass(self):
        parser = Parser(self.input_file)
        rom_address = 0

        while parser.has_more_lines():
            parser.advance()
            instruction_type = parser.instruction_type()
            
            if instruction_type == 'L_INSTRUCTION':
                label = parser.symbol()
                self.symbol_table.add_entry(label, rom_address)
            
            else: 
                rom_address += 1

    def second_pass(self):
        parser = Parser(self.input_file)
        
        with open(self.output_file, 'w') as output:
            while parser.has_more_lines():
                parser.advance()
                instr_type = parser.instruction_type()
                
                binary_line = ""
                
                if instr_type == 'L_INSTRUCTION':
                    continue
                
                elif instr_type == 'C_INSTRUCTION':
                    bin_dest = self.code.dest(parser.dest())
                    bin_comp = self.code.comp(parser.comp())
                    bin_jump = self.code.jump(parser.jump())
                    binary_line = '111' + bin_comp + bin_dest + bin_jump
                
                elif instr_type == 'A_INSTRUCTION':
                    symbol = parser.symbol()
                    address = 0
                    
                    if symbol.isdigit():
                        address = int(symbol)
                    else:
                        if self.symbol_table.contains(symbol):
                            address = self.symbol_table.get_address(symbol)
                        else:
                            self.symbol_table.add_entry(symbol, self.next_ram_address)
                            address = self.next_ram_address
                            self.next_ram_address += 1
                    
                    binary_line = f'{address:016b}'
                
                if binary_line:
                    output.write(binary_line + '\n')
