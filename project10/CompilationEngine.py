class CompilationEngine:
    def __init__(self, tokenizer, output_file):
        """ 
        initializes the tokenizer and the output file. calls the first token to begin
        """
        self.tokenizer = tokenizer
        self.output_file = output_file
        if self.tokenizer.has_more_tokens():
            self.tokenizer.advance()

    def _write_xml_tag(self, tag, content):
        """prints the tokens in xml format"""
        xml_changes = {
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            '&': '&amp;'
        }
        xml_content = xml_changes.get(content, content)
        self.output_file.write(f"<{tag}> {xml_content} </{tag}>\n")
    

    def compile_class(self):
        """
        translates the whole class
        """
        self.output_file.write("<class>\n")
        
        # 'class'
        self._write_xml_tag("keyword", self.tokenizer.current_token)
        self.tokenizer.advance()
        
        # className (identifier)
        self._write_xml_tag("identifier", self.tokenizer.current_token)
        self.tokenizer.advance()
        
        # '{'
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        self.tokenizer.advance()
        
        # VarDec
        while self.tokenizer.current_token in ['static', 'field']:
            self.compile_class_var_dec()

        # SubRoutine
        while self.tokenizer.current_token in ['method', 'function', 'constructor']:
            self.compile_subroutine()

        # "}"
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        
        self.output_file.write("</class>\n")

    def compile_class_var_dec(self):
        """('static' | 'field') type varName (',' varName)* ';'"""
        self.output_file.write("<classVarDec>\n")
        # ('static' | 'field')
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # type or object
        t_type = self.tokenizer.token_type()
        if t_type == "KEYWORD":
            self._write_xml_tag("keyword", self.tokenizer.current_token)
        else:
            self._write_xml_tag("identifier", self.tokenizer.current_token)
        self.tokenizer.advance()
        # varName
        self._write_xml_tag("identifier", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # (',' varName)*
        while self.tokenizer.current_token == ",": 
            self._write_xml_tag("symbol", self.tokenizer.current_token)
            self.tokenizer.advance()
            self._write_xml_tag("identifier", self.tokenizer.current_token)
            self.tokenizer.advance()
         # ";"
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        self.tokenizer.advance()
        self.output_file.write("</classVarDec>\n")

    def compile_subroutine(self):
        """('constructor'|'function'|'method') ('void'|type) subroutineName '(' parameterList ')' subroutineBody"""
        self.output_file.write("<subroutineDec>\n")
        # ('constructor'|'function'|'method')
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # ('void'|type)
        t_type = self.tokenizer.token_type() 
        if t_type == "KEYWORD":
            self._write_xml_tag("keyword", self.tokenizer.current_token)
        else:
            self._write_xml_tag("identifier", self.tokenizer.current_token)
        self.tokenizer.advance()
        # subroutineName
        self._write_xml_tag("identifier", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # "("
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # parameterList
        self.compile_parameter_list()
        # ")"                
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # subroutineBody
        self.compile_subroutine_body()

        self.output_file.write("</subroutineDec>\n")

    def compile_subroutine_body(self):
        """
        Translates a subroutine's body.
        Grammar: '{' varDec* statements '}'
        """
        self.output_file.write("<subroutineBody>\n")
        # "{"
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        self.tokenizer.advance()
        # (varDec)*
        while self.tokenizer.current_token == 'var':
            self.compile_var_dec()  
        # (statement)*
        self.compile_statements()
        # "}"
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        self.tokenizer.advance()
        
        self.output_file.write("</subroutineBody>\n")

    def compile_parameter_list(self):
        """((type varName) (',' type varName)*)?"""
        self.output_file.write("<parameterList>\n")
        if self.tokenizer.current_token != ")":
            # (object|type)
            t_type = self.tokenizer.token_type() 
            if t_type == "KEYWORD":
                self._write_xml_tag("keyword", self.tokenizer.current_token)
            else:
                self._write_xml_tag("identifier", self.tokenizer.current_token)
            self.tokenizer.advance()
            # var name
            self._write_xml_tag("identifier", self.tokenizer.current_token) 
            self.tokenizer.advance()

            while(self.tokenizer.current_token == ","):
                # ","
                self._write_xml_tag("symbol", self.tokenizer.current_token) 
                self.tokenizer.advance()
                # (object|type)
                t_type = self.tokenizer.token_type() 
                if t_type == "KEYWORD":
                    self._write_xml_tag("keyword", self.tokenizer.current_token)
                else:
                    self._write_xml_tag("identifier", self.tokenizer.current_token)
                self.tokenizer.advance()
                # var name
                self._write_xml_tag("identifier", self.tokenizer.current_token) 
                self.tokenizer.advance()

        self.output_file.write("</parameterList>\n")

    def compile_var_dec(self):
        """'var' type varName (',' varName)* ';'"""
        self.output_file.write("<varDec>\n")
        # ('var')
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # type or object
        t_type = self.tokenizer.token_type()
        if t_type == "KEYWORD":
            self._write_xml_tag("keyword", self.tokenizer.current_token)
        else:
            self._write_xml_tag("identifier", self.tokenizer.current_token)
        self.tokenizer.advance()
        # varName
        self._write_xml_tag("identifier", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # (',' varName)*
        while self.tokenizer.current_token == ",": 
            self._write_xml_tag("symbol", self.tokenizer.current_token)
            self.tokenizer.advance()
            self._write_xml_tag("identifier", self.tokenizer.current_token)
            self.tokenizer.advance()
            # ";"
        self._write_xml_tag("symbol", self.tokenizer.current_token)
        self.tokenizer.advance()
        self.output_file.write("</varDec>\n")

    def compile_statements(self):
        """statement*"""
        self.output_file.write("<statements>\n")
        while self.tokenizer.current_token in ['if', 'while', 'let', 'do', 'return']:
            current = self.tokenizer.current_token
            
            if current == 'if':
                self.compile_if()
                continue
            if current == 'while':
                self.compile_while()
                continue
            if current == 'let':
                self.compile_let()
                continue
            if current == 'return':
                self.compile_return()
                continue
            if current == 'do':
                self.compile_do()
                continue

        self.output_file.write("</statements>\n")

    def compile_do(self):
        """'do' subroutineCall ';'"""
        self.output_file.write("<doStatement>\n")
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()

        self.compile_subroutine_call()

        self.output_file.write("</doStatement>\n")

    def compile_let(self):
        """'let' varName ('[' expression ']')? '=' expression ';'"""
        self.output_file.write("<letStatement>\n")
        # 'let'
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # varName
        self._write_xml_tag("identifier", self.tokenizer.current_token) 
        self.tokenizer.advance()
        if self.tokenizer.current_token == '[':
            # "["
            self._write_xml_tag("symbol", self.tokenizer.current_token) 
            self.tokenizer.advance()
            # expression
            self.compile_expression()
            # "]"
            self._write_xml_tag("symbol", self.tokenizer.current_token) 
            self.tokenizer.advance()
        # "="
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # expression
        self.compile_expression()
        # ";"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()

        self.output_file.write("</letStatement>\n")

    def compile_while(self):
        """'while' '(' expression ')' '{' statements '}'"""
        self.output_file.write("<whileStatement>\n")
        # 'while'
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # "("
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # expression
        self.compile_expression()
        # ")"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # "{"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # statements
        self.compile_statements()
        # "}"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()

        self.output_file.write("</whileStatement>\n")

    def compile_return(self):
        """'return' expression? ';'"""
        self.output_file.write("<returnStatement>\n")
        # 'while'
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # expression
        if self.tokenizer.current_token != ';':
            self.compile_expression()
        # ';'
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        self.output_file.write("</returnStatement>\n")

    def compile_if(self):
        """'if' '(' expression ')' '{' statements '}' ('else' '{' statements '}')?"""
        self.output_file.write("<ifStatement>\n")
        # 'if'
        self._write_xml_tag("keyword", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # "("
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # expression
        self.compile_expression()
        # ")"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # "{"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        # statements
        self.compile_statements()
        # "}"
        self._write_xml_tag("symbol", self.tokenizer.current_token) 
        self.tokenizer.advance()
        if self.tokenizer.current_token == "else":
            # 'else'
            self._write_xml_tag("keyword", self.tokenizer.current_token) 
            self.tokenizer.advance()
            # "{"
            self._write_xml_tag("symbol", self.tokenizer.current_token) 
            self.tokenizer.advance()
            # statements
            self.compile_statements()
            # "}"
            self._write_xml_tag("symbol", self.tokenizer.current_token) 
            self.tokenizer.advance()
        
        self.output_file.write("</ifStatement>\n")

    def _compile_subroutine_call(self):
        """
        subroutineName '(' expressionList ')' | 
        (className | varName) '.' subroutineName '(' expressionList ')'
        """
        # subroutineName OR (className | varName)
        self._write_xml_tag("identifier", self.tokenizer.current_token)
        self.tokenizer.advance()
        
        # '.' ?
        if self.tokenizer.current_token == '.':
            self._write_xml_tag("symbol", '.')
            self.tokenizer.advance()
            
            # subroutineName
            self._write_xml_tag("identifier", self.tokenizer.current_token)
            self.tokenizer.advance()
            
        # '('
        self._write_xml_tag("symbol", '(')
        self.tokenizer.advance()
        
        # expressionList
        self.compile_expression_list()
        
        # ')'
        self._write_xml_tag("symbol", ')')
        self.tokenizer.advance()

    def compile_expression(self):
        """term (op term)*"""
        self.output_file.write("<expression>\n")
        # term
        self.compile_term()
        while self.tokenizer.current_token in self.tokenizer.OPS:
            # op
            self._write_xml_tag("symbol", self.tokenizer.current_token) 
            self.tokenizer.advance()
            # term
            self.compile_term()
        self.output_file.write("</expression>\n")

    def compile_term(self):
        """integerConstant | stringConstant | keywordConstant | varName | 
        varName '[' expression ']' | subroutineCall | '(' expression ')' | unaryOp term"""      
        self.output_file.write("<term>\n")

        token_type = self.tokenizer.token_type()
        token = self.tokenizer.current_token

        # integerConstant
        if token_type == "INT_CONST":
            self._write_xml_tag("integerConstant", token)
            self.tokenizer.advance()

        # stringConstant
        elif token_type == "STRING_CONST":
            self._write_xml_tag("stringConstant", token[1:-1])
            self.tokenizer.advance()

        # keyword 
        elif token_type == "KEYWORD":
            self._write_xml_tag("keyword", token)
            self.tokenizer.advance()

        # '(' expression ')'
        elif token == '(':
            self._write_xml_tag("symbol", '(')
            self.tokenizer.advance()
            self.compile_expression()
            self._write_xml_tag("symbol", ')')
            self.tokenizer.advance()

        # unaryOp term
        elif token in ['-', '~']:
            self._write_xml_tag("symbol", token)
            self.tokenizer.advance()
            self.compile_term()

        # IDENTIFIER 
        elif token_type == "IDENTIFIER":
            next_token = self.tokenizer.peek() 

            # Array
            if next_token == '[':
                self._write_xml_tag("identifier", token) 
                self.tokenizer.advance()
                self._write_xml_tag("symbol", '[')
                self.tokenizer.advance()
                self.compile_expression()
                self._write_xml_tag("symbol", ']')
                self.tokenizer.advance()

            # Subroutine call
            elif next_token in ('(', '.'):
                self._compile_subroutine_call()

            # varName
            else:
                self._write_xml_tag("identifier", token)
                self.tokenizer.advance()

        self.output_file.write("</term>\n")

    def compile_expression_list(self):
        """(expression (',' expression)* )?"""
        self.output_file.write("<expressionList>\n")
        
        if self.tokenizer.current_token != ')':   
            # expression
            self.compile_expression()
            while self.tokenizer.current_token == ",":
                # ","
                self._write_xml_tag("symbol", self.tokenizer.current_token) 
                self.tokenizer.advance()
                # expression
                self.compile_expression()

        self.output_file.write("</expressionList>\n")
