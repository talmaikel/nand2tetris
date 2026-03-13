import sys
import os

class CodeWriter:
    def __init__(self, output_file):
        self.output_file = open(output_file, 'w')
        self.file_name = "" 
        self.label_counter = 0 
        self.call_count = 0
        self.current_function = ""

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
        

        if command == "C_PUSH":
            if segment == "constant":
                self.output_file.write(f"@{index}\n")
                self.output_file.write("D=A\n")
                self.output_file.write("@SP\n")
                self.output_file.write("A=M\n")
                self.output_file.write("M=D\n")
                self.output_file.write("@SP\n")
                self.output_file.write("M=M+1\n")

            elif segment in segment_map:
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

    def write_label(self, label):
        full_label = f"{self.current_function}${label}" if self.current_function else label
        self.output_file.write(f"({full_label})\n")

    def write_goto(self, label):
        full_label = f"{self.current_function}${label}" if self.current_function else label
        self.output_file.write(f"@{full_label}\n")
        self.output_file.write("0;JMP\n")

    def write_if(self, label):
        self.output_file.write("@SP\n")
        self.output_file.write("AM=M-1\n")
        self.output_file.write("D=M\n")
        full_label = f"{self.current_function}${label}" if self.current_function else label
        self.output_file.write(f"@{full_label}\n")
        self.output_file.write("D;JNE\n")

    def write_call(self, name, nArgs):
    # Generate a unique return address label using a counter
        return_label = f"{name}${self.call_count}"
        self.call_count += 1
        
        self.output_file.write(f"// call {name} {nArgs}\n")
        # Push return address, LCL, ARG, THIS, THAT onto the stack
        segments = [return_label, "LCL", "ARG", "THIS", "THAT"]
        for seg in segments:
            if seg == return_label:
                self.output_file.write(f"@{seg}\n")
                self.output_file.write("D=A\n") 
            else:
                self.output_file.write(f"@{seg}\n")
                self.output_file.write("D=M\n")
                
            # Push D to stack logic
            self.output_file.write("@SP\n")
            self.output_file.write("A=M\n")
            self.output_file.write("M=D\n")
            self.output_file.write("@SP\n")
            self.output_file.write("M=M+1\n")

        # Reposition ARG
        self.output_file.write("@SP\n")
        self.output_file.write("D=M\n")
        self.output_file.write(f"@{int(nArgs) + 5}\n")
        self.output_file.write("D=D-A\n")
        self.output_file.write("@ARG\n")
        self.output_file.write("M=D\n")

        # Reposition LCL
        self.output_file.write("@SP\n")
        self.output_file.write("D=M\n")
        self.output_file.write("@LCL\n")
        self.output_file.write("M=D\n")

        self.output_file.write(f"@{name}\n")
        self.output_file.write("0;JMP\n")
        self.output_file.write(f"({return_label})\n")

    def write_function(self, name, nVars):
        self.current_function = name
        self.output_file.write(f'({name})\n')
        self.output_file.write("@0\n")
        self.output_file.write("D=A\n")
        for i in range(nVars):
            self.output_file.write("@SP\n")
            self.output_file.write("A=M\n")
            self.output_file.write("M=D\n")
            self.output_file.write("@SP\n")
            self.output_file.write("M=M+1\n")

    def write_return(self):
        self.output_file.write("@LCL\n")
        self.output_file.write("D=M\n")
        self.output_file.write("@13\n")
        self.output_file.write("M=D\n")
        self.output_file.write("@5\n")
        self.output_file.write("D=D-A\n")
        self.output_file.write("A=D\n")
        self.output_file.write("D=M\n")
        self.output_file.write("@14\n")
        self.output_file.write("M=D\n")
        self.output_file.write("@SP\n")
        self.output_file.write("A=M-1\n")
        self.output_file.write("D=M\n")
        self.output_file.write("@ARG\n")
        self.output_file.write("A=M\n")
        self.output_file.write("M=D\n")
        self.output_file.write("D=A+1\n")
        self.output_file.write("@SP\n")
        self.output_file.write("M=D\n")
        
        count = 1
        for seg in ["THAT","THIS", "ARG", "LCL"]: #restore segments
            self.output_file.write("@13\n")
            self.output_file.write("D=M\n")
            self.output_file.write(f"@{count}\n")
            self.output_file.write("A=D-A\n")
            self.output_file.write("D=M\n")
            self.output_file.write(f"@{seg}\n")
            self.output_file.write("M=D\n")
            count += 1
        
        # Jump to return address
        self.output_file.write("@14\n")
        self.output_file.write("A=M\n") 
        self.output_file.write("0;JMP\n")
        
    def close(self):
        self.output_file.close()

