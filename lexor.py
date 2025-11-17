from Tokens import *
from code_inst import rcode_inst
import json

class Lexer:
    def __init__(self, inst):
        self.inst = inst
        self.pos = -1
        self.curr_char = None
        self.next_char()
        with open('./vareaboll.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        self.vars = data
        with open('./func.json', 'r', encoding='utf-8') as f:
            data2 = json.load(f)
        self.funcs = data2
    
    def save_vars(self):
        with open('./vareaboll.json', 'w', encoding='utf-8') as f:
            json.dump(self.vars, f, ensure_ascii=False, indent=4)
    def save_func(self):
        with open('./func.json', 'w', encoding='utf-8') as f:
            json.dump(self.funcs, f, ensure_ascii=False, indent=4)

    def next_char(self):
        self.pos += 1
        self.curr_char = self.inst[self.pos] if self.pos < len(self.inst) else None
        
    def make_Token(self):
        token_list = []
        while self.curr_char is not None:
            if self.curr_char in " \t":
                self.next_char()
            elif self.curr_char in DI:
                token_list.append(self.make_number())
            elif self.curr_char in ALL_CHAR:
                token_list.append(self.charl())
            elif self.curr_char == '+':
                token_list.append(Token(TT_PLUSE))
                self.next_char()
            elif self.curr_char == '-':
                token_list.append(Token(TT_MINES))
                self.next_char()
            elif self.curr_char == '*':
                token_list.append(Token(TT_MUL))
                self.next_char()
            elif self.curr_char == '=':
                token_list.append(Token(EQUAL))
                self.next_char()
            elif self.curr_char == '/':
                token_list.append(Token(TT_DIV))
                self.next_char()
            elif self.curr_char == '(':
                token_list.append(Token(TT_LB))
                self.next_char()
            elif self.curr_char == ')':
                token_list.append(Token(TT_RB))
                self.next_char()
            elif self.curr_char == '[':
                token_list.append(Token(TT_LTB))
                self.next_char()
            elif self.curr_char == ']':
                token_list.append(Token(TT_RTB))
                self.next_char()
            elif self.curr_char == '{':
                token_list.append(Token(TT_LSB))
                self.next_char()
            elif self.curr_char == '}':
                token_list.append(Token(TT_RSB))
            elif self.curr_char == ',':
                token_list.append(Token(TT_COMMA))
                self.next_char()
            elif self.curr_char == '"':
                token_list.append(self.make_string())
            else:
                self.next_char()
        return token_list
    
    def make_number(self):
        string = ""
        is_float = False
        while self.curr_char is not None and self.curr_char in DI + '.':
            if self.curr_char == '.':
                if is_float:
                    break
                is_float = True
            string += self.curr_char
            self.next_char()
        if is_float:
            return Token(TT_FLOAT, float(string))
        else:
            return Token(TT_INT, int(string))
        
    def charl(self):
        string = ""
        while self.curr_char is not None and self.curr_char in ALL_CHAR:
            string += self.curr_char
            self.next_char()
        return Token(CHAR, string)
    
    def make_string(self):
        self.next_char()
        string = ""
        while self.curr_char is not None and self.curr_char != '"':
            string += self.curr_char
            self.next_char()
        self.next_char()
        return Token(STR_I, string)

    def evaluate_expression(self, tokens):
        expr = ""
        for token in tokens:
            if token.type in (TT_INT, TT_FLOAT):
                expr += str(token.value)
            elif token.type == CHAR:
                if token.value in self.vars:
                    val = self.vars[token.value]
                    if isinstance(val, str):
                        expr += f'"{val}"'
                    else:
                        expr += str(val)
                else:
                    raise ValueError(f"Variable '{token.value}' not found")
            elif token.type == STR_I:
                expr += f'"{token.value}"'
            elif token.type == TT_PLUSE:
                expr += "+"
            elif token.type == TT_MINES:
                expr += "-"
            elif token.type == TT_MUL:
                expr += "*"
            elif token.type == TT_DIV:
                expr += "/"
            elif token.type == TT_LB:
                expr += "("
            elif token.type == TT_RB:
                expr += ")"
        return eval(expr)

    def collect_tokens_until_end(self, arr, start_index):
        tokens_inside = []
        j = start_index
        depth = 0
        while j < len(arr):
            if arr[j].type == TT_LB:
                depth += 1
            elif arr[j].type == TT_RB:
                if depth == 0:
                    break
                depth -= 1
            tokens_inside.append(arr[j])
            j += 1
            if depth <= 0 and (j >= len(arr) or arr[j].type in (CHAR, TT_COMMA)):
                break
        return tokens_inside, j
    
    def code_inst(self):
        return rcode_inst(self)
