import os

class JackTokenizer:
    KEYWORDS = {
        'class', 'constructor', 'function', 'method', 'field', 'static', 
        'var', 'int', 'char', 'boolean', 'void', 'true', 'false', 
        'null', 'this', 'let', 'do', 'if', 'else', 'while', 'return'
    }

    SYMBOLS = {
        '{', '}', '(', ')', '[', ']', '.', ',', ';', '+', '-', '*', '/', 
        '&', '|', '<', '>', '=', '~'
    }

    OPS = {
        '+', '-', '*', '/', '&', '|', '<', '>', '=', '~'
    }
    
    def __init__(self, input_file):
        """
        open the input file and gets ready to tokenize it.
        """
        with open(input_file, 'r') as f:
            content = f.read()
        
        self.clean_code = self._remove_comments(content)
        self.tokens = self._tokenize(self.clean_code)
        self.current_token = None
        self.index = -1

    def _remove_comments(self, text):
        """
        removes all comments from the input text.
        """
        idx = 0
        length = len(text)
        while idx < length:
            if text[idx] == '"':
                idx += 1
                while idx < length and text[idx] != '"':
                    idx += 1
                idx += 1  # Skip closing quote
            elif text[idx:idx+2] == '//':
                end_idx = text.find('\n', idx)
                if end_idx == -1:
                    return text[:idx]
                text = text[:idx] + text[end_idx:]
                length = len(text)
            elif text[idx:idx+2] == '/*':
                end_idx = text.find('*/', idx+2)
                if end_idx == -1:
                    return text[:idx]
                text = text[:idx] + text[end_idx+2:]
                length = len(text)
            else:
                idx += 1
    
        return text

    def _tokenize(self, text):
        """
       converts the cleaned code into a list of tokens.
        """
        tokens = []
        idx = 0
        length = len(text)
        while idx < length:
            if text[idx].isspace(): # ignore whitespace
                idx += 1
                continue
            if text[idx] in self.SYMBOLS: # SYMBOL
                tokens.append(text[idx])
                idx += 1
                continue
            if text[idx] == '"': # String 
                end_idx = text.find('"', idx + 1)
                tokens.append(text[idx:end_idx + 1])
                idx = end_idx + 1
                continue
            if text[idx].isdigit(): # Integer
                start_idx = idx
                while idx < length and text[idx].isdigit():
                    idx += 1
                tokens.append(text[start_idx:idx])
                continue
            if text[idx].isalpha() or text[idx] == '_': # Keyword or Identifier
                start_idx = idx
                while idx < length and (text[idx].isalpha() or text[idx] == '_' or text[idx].isdigit()):
                    idx += 1
                tokens.append(text[start_idx:idx])
                continue
            else:   # Edge case: skip unrecognized characters
                idx += 1  
        
        return tokens

    def has_more_tokens(self) -> bool:
        """return true if has more tokens."""
        return (self.index + 1) < len(self.tokens)

    def advance(self): 
        """advances to the next token."""
        if self.has_more_tokens():
            self.index += 1
            self.current_token = self.tokens[self.index]
    
    def token_type(self):
        """
        returns the current token's type.
        """
        token = self.current_token

        if token in self.SYMBOLS:
            return "SYMBOL"
        if token in self.KEYWORDS:
            return "KEYWORD"
        if token.startswith('"'):
            return "STRING_CONST"
        if token.isdigit():
            return "INTEGER_CONST"
        else:
            return "IDENTIFIER"
       

    def keyword(self):
        """returns keyword as a string"""
        return self.current_token

    def symbol(self):
        """returns the symbol as a character"""
        return self.current_token

    def identifier(self):
        """returns the identifier as a string"""
        return self.current_token

    def int_val(self):
        """returns the value as an integer"""
        return int(self.current_token)

    def string_val(self):
        """returns the string content"""
        return self.current_token.strip('"')