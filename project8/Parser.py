import sys
import os



class Parser:
   
    def __init__(self, input_file):
        with open(input_file, 'r') as f:
            self.lines = f.readlines()
        
        self.commands = []
        for l in self.lines:
            l = l.split('//')[0].strip()
            if l:
                self.commands.append(l)
        
        self.current_command = None
        self.current_index = 0

    def has_more_commands(self):
        return self.current_index < len(self.commands)

    def advance(self):
        self.current_command = self.commands[self.current_index]
        self.current_index += 1

    def command_type(self):
        cmd = self.current_command.split()[0]
        
        if cmd in ['add', 'sub', 'neg', 'eq', 'gt', 'lt', 'and', 'or', 'not']:
            return "C_ARITHMETIC"
        elif cmd == 'push':
            return "C_PUSH"
        elif cmd == 'pop':
            return "C_POP"
        elif cmd == 'label':
            return "C_LABEL"
        elif cmd == 'goto':
            return "C_GOTO"
        elif cmd == 'if-goto':
            return "C_IF"
        elif cmd == 'function':
            return "C_FUNCTION"
        elif cmd == 'return':
            return "C_RETURN"
        elif cmd == 'call':
            return "C_CALL"
        return None

    def arg1(self):
        if self.command_type() == "C_ARITHMETIC":
            return self.current_command.split()[0]
        elif self.command_type() == "C_RETURN":
            return None
        return self.current_command.split()[1]

    def arg2(self):
        if self.command_type() in ["C_PUSH", "C_POP", "C_FUNCTION", "C_CALL"]:
            return int(self.current_command.split()[2])
        return None

