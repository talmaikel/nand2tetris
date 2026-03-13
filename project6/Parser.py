import sys

class Parser:

    # fields:
    # self.line will hold the cleaned lines of code
    # self.current_index will track the current line being processed
    # self.current_instruction will hold the current instruction being processed
    def __init__(self, input_file): 
        with open(input_file, 'r') as file:
            raw_lines = file.readlines()
        self.line = []
        for line in raw_lines:
            line = line.split('//')[0].strip()  
            if line:
                self.line.append(line)
        self.current_index = 0
        self.current_instruction = None
    # Returns true if there are more lines to process
    def has_more_lines(self):
        if self.current_index < len(self.line):
            return True
        return False
    # Advances to the next line and makes it the current instruction
    def advance(self):
       self.current_instruction = self.line[self.current_index]
       self.current_index += 1
    # Returns the type of the current instruction
    def instruction_type(self):
        if(self.current_instruction.startswith('@')):
            return 'A_INSTRUCTION'
        elif(self.current_instruction.startswith('(') and self.current_instruction.endswith(')')):
            return 'L_INSTRUCTION'
        else:
            return 'C_INSTRUCTION'
    # Returns the symbol or decimal of the current instruction
    def symbol(self):
        if self.instruction_type() == 'A_INSTRUCTION':
            return self.current_instruction[1:]
        elif self.instruction_type() == 'L_INSTRUCTION':
            return self.current_instruction[1:-1]

    def dest(self):
        if self.instruction_type() == 'C_INSTRUCTION':
            if '=' in self.current_instruction:
                return self.current_instruction.split('=')[0]
            return 'null'

    def comp(self):
        if self.instruction_type() == 'C_INSTRUCTION':
            instr = self.current_instruction
            if '=' in instr:
                instr = instr.split('=')[1]
            if ';' in instr:
                instr = instr.split(';')[0]
            return instr
        return 'null'

    def jump(self):
        if self.instruction_type() == 'C_INSTRUCTION':
            if ';' in self.current_instruction:
                return self.current_instruction.split(';')[1]
            return 'null'
