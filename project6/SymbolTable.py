class SymbolTable:
    print("SymbolTable.py loaded")
    def __init__(self):
        # Initialize the symbol table with predefined symbols
        self.table = {
            'R0': 0,
            'R1': 1,
            'R2': 2,
            'R3': 3,
            'R4': 4,
            'R5': 5,
            'R6': 6,
            'R7': 7,
            'R8': 8,
            'R9': 9,
            'R10': 10,
            'R11': 11,
            'R12': 12,
            'R13': 13,
            'R14': 14,
            'R15': 15,
            'SCREEN': 16384,
            'KBD': 24576,
            'SP': 0,
            'LCL': 1,
            'ARG': 2,
            'THIS': 3,
            'THAT': 4
        }
        self.next_available_address = 16

    # Adds a new symbol with its address to the table
    def add_entry(self, symbol, address):
        if(symbol not in self.table):
            self.table[symbol] = address
    # Checks if the symbol is already in the table
    def contains(self, symbol):
        return symbol in self.table
    # Returns the address associated with the symbol or None if not found
    def get_address(self, symbol):
        return self.table.get(symbol)
        