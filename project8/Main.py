import sys
import os
from Parser import Parser
from CodeWriter import CodeWriter 

class VMTranslator:
    def __init__(self, input_path):
        self.input_path = input_path
        self.is_dir = os.path.isdir(input_path)
        
        if self.is_dir:
            base_path = os.path.normpath(input_path)
            dirname = os.path.basename(base_path)
            self.output_path = os.path.join(base_path, dirname + ".asm")
        else: # input is a single .vm file (with .vm extension or not)
            if input_path.endswith('.vm'):
                self.output_path = input_path[:-3] + '.asm'
            else:
                raise ValueError("Input file must have a .vm extension")

    def translate(self):
        code_writer = CodeWriter(self.output_path)
        
        vm_files = []
        if self.is_dir:
            for filename in os.listdir(self.input_path):
                if filename.endswith(".vm"):
                    full_path = os.path.join(self.input_path, filename)
                    vm_files.append(full_path)
            # Write bootstrap code
            code_writer.output_file.write("@256\n")
            code_writer.output_file.write("D=A\n")
            code_writer.output_file.write("@SP\n")
            code_writer.output_file.write("M=D\n")
            code_writer.write_call("Sys.init", 0)        
        else:
            vm_files.append(self.input_path)


        for vm_file in vm_files:
            parser = Parser(vm_file)
            filename_only = os.path.basename(vm_file).replace('.vm', '')
            code_writer.set_file_name(filename_only)
            
            while parser.has_more_commands():
                parser.advance()
                cmd_type = parser.command_type()

                if cmd_type == "C_ARITHMETIC":
                    code_writer.write_arithmetic(parser.arg1())
                
                elif cmd_type == "C_PUSH" or cmd_type == "C_POP":
                    code_writer.write_push_pop(cmd_type, parser.arg1(), parser.arg2())

                elif cmd_type == "C_LABEL":
                    code_writer.write_label(parser.arg1())
                
                elif cmd_type == "C_GOTO":
                    code_writer.write_goto(parser.arg1())
                
                elif cmd_type == "C_IF":
                    code_writer.write_if(parser.arg1())

                elif cmd_type == "C_FUNCTION":
                    code_writer.write_function(parser.arg1(), parser.arg2())
                
                elif cmd_type == "C_CALL":
                    code_writer.write_call(parser.arg1(), parser.arg2())

                elif cmd_type == "C_RETURN":
                    code_writer.write_return()
            
        code_writer.close()

if __name__ == "__main__":
    if len(sys.argv) == 2:
        input_file = sys.argv[1]
        print(f"Translating {input_file}...") 
        VMTranslator(input_file).translate()
        print("Done!")
        