import sys
import os
import Parser

class CodeWriter:
    def __init__(self, output_file):
        self.output_file = open(output_file, 'w')
        self.file_name = "" 
        self.label_counter = 0 

    def set_file_name(self, filename):
        self.file_name = filename

    def write_arithmetic(self, command):
        #['add', 'sub', 'neg', 'eq', 'gt', 'lt', 'and', 'or', 'not']
        self.output_file.write(f"// {command}\n")
        ops_dict = {"eq": "JEQ", "gt": "JGT", "lt": "JLT", "add": "+", "sub": "-", 
                    "and": "&", "or": "|", "neg": "-", "not": "!"}
        
        if command in ["add", "sub", "and", "or"]:
            self.output_file.write("@SP\n")
            self.output_file.write("AM=M-1\n") 
            self.output_file.write("D=M\n")  
            self.output_file.write("A=A-1\n") 
            if command == "sub": #sides matter
                self.output_file.write(f"M=M{ops_dict[command]}D\n") 
            else:
                self.output_file.write(f"M=D{ops_dict[command]}M\n")
        
        elif command in ["neg", "not"]:
            self.output_file.write("@SP\n")
            self.output_file.write("A=M-1\n") 
            self.output_file.write(f"M={ops_dict[command]}M\n")
       
        elif command in ["eq", "gt", "lt"]:
            label_true = f"TRUE_{self.label_counter}"
            label_end = f"END_{self.label_counter}"
            self.label_counter += 1

            # Subtract top two stack values
            self.output_file.write("@SP\n")
            self.output_file.write("AM=M-1\n")  
            self.output_file.write("D=M\n")
            self.output_file.write("A=A-1\n") 
            self.output_file.write("D=M-D\n") 

            # Determine jump condition
            jump_type = ops_dict[command]

            self.output_file.write(f"@{label_true}\n")
            self.output_file.write(f"D;{jump_type}\n")
            
            # False case: write 0
            self.output_file.write("@SP\n")
            self.output_file.write("A=M-1\n")
            self.output_file.write("M=0\n")
            self.output_file.write(f"@{label_end}\n")
            self.output_file.write("0;JMP\n")
            
            # True case: write -1
            self.output_file.write(f"({label_true})\n")
            self.output_file.write("@SP\n")
            self.output_file.write("A=M-1\n")
            self.output_file.write("M=-1\n")
            
            self.output_file.write(f"({label_end})\n")

    def write_push_pop(self, command, segment, index):
       
        segment_map = {"local": "LCL", "argument": "ARG", "this": "THIS", "that": "THAT"}
        
        self.output_file.write(f"// {command} {segment} {index}\n")

        if command == "C_PUSH":

            if segment == "constant":
                self.output_file.write(f"@{index}\n")
                self.output_file.write("D=A\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

            elif segment in segment_map: #local, argument, this, that
                self.output_file.write(f"@{segment_map[segment]}\n")
                self.output_file.write("D=M\n")
                self.output_file.write(f"@{index}\n")
                self.output_file.write("A=D+A\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

            elif segment == "temp":
                self.output_file.write("@5\n")
                self.output_file.write("D=A\n")
                self.output_file.write(f"@{index}\n")
                self.output_file.write("A=D+A\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

            elif segment == "pointer":
                label = "THIS" if index == 0 else "THAT"
                self.output_file.write(f"@{label}\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

            elif segment == "static":
                self.output_file.write(f"@{self.file_name}.{index}\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

        elif command == "C_POP":
            if segment in segment_map:
                self.output_file.write(f"@{segment_map[segment]}\n")
                self.output_file.write("D=M\n")
                self.output_file.write(f"@{index}\n")
                self.output_file.write("D=D+A\n")
                self.output_file.write("@R13\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("AM=M-1\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@R13\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")

            elif segment == "temp":
                self.output_file.write("@5\n")
                self.output_file.write("D=A\n")
                self.output_file.write(f"@{index}\n")
                self.output_file.write("D=D+A\n")
                self.output_file.write("@R13\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("AM=M-1\n")
                self.output_file.write("D=M\n")
                self.output_file.write("@R13\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")

            elif segment == "pointer":
                label = "THIS" if index == 0 else "THAT"
                self.output_file.write("@SP\n")
                self.output_file.write("AM=M-1\n")
                self.output_file.write("D=M\n")
                self.output_file.write(f"@{label}\n")
                self.output_file.write("M=D\n")

            elif segment == "static":
                self.output_file.write("@SP\n")
                self.output_file.write("AM=M-1\n")
                self.output_file.write("D=M\n")
                self.output_file.write(f"@{self.file_name}.{index}\n")
                self.output_file.write("M=D\n")
    
    def close(self):
        self.output_file.write("(END)\n")
        self.output_file.write("@END\n")
        self.output_file.write("0;JMP\n")
        self.output_file.close()

