import os
import sys
from JackTokenizer import JackTokenizer
from CompilationEngine import CompilationEngine

def analyze_file(input_path, output_path):
    """Processes a single .jack file into an .xml file."""
    with open(output_path, 'w') as output_file:
        tokenizer = JackTokenizer(input_path)
        engine = CompilationEngine(tokenizer, output_file)
        engine.compile_class()

def main():
    if len(sys.argv) != 2:
        print("Usage: python JackAnalyzer.py [file.jack | directory]")
        return

    input_arg = sys.argv[1]
    
    # check directory or a single file
    if os.path.isdir(input_arg):
        input_dir = input_arg.rstrip('/')
        jack_files = [f for f in os.listdir(input_dir) if f.endswith('.jack')]
        
        for f in jack_files:
            input_path = os.path.join(input_dir, f)
            output_path = input_path.replace('.jack', '.xml')
            analyze_file(input_path, output_path)
            print(f"Compiled: {f} -> {output_path}")
            
    elif input_arg.endswith('.jack'):
        output_path = input_arg.replace('.jack', '.xml')
        analyze_file(input_arg, output_path)
        print(f"Compiled: {input_arg} -> {output_path}")
    else:
        print("Error: Input must be a .jack file or a directory containing .jack files.")

if __name__ == "__main__":
    main()