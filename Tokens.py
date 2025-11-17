DI = "0123456789"
TT_INT = "INT"
TT_FLOAT = "FLOAT"
TT_PLUSE = "PLUSE"
TT_MINES = "MINUS"
TT_MUL = "MUL"
EQUAL = "EQUAL"
TT_DIV = "DIV"
TT_LB = "LB"
TT_RB = "RB"
TT_LSB = "LSB"
TT_RSB = "RSB"
TT_COMMA = "COMMA"
TT_LTB = "LTB"
TT_RTB = "RTB"
CHAR = "string"
ALL_CHAR = "qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"
STR_I = "STRING_I"
NEW_VAR = "NEW_VAR"
PRINT = "PRINT"
NEW_FUNC = "NEW_FUNC"

INST_INPUT = "input"
INST_VAR = "var"
INST_PRINT = "print"
INST_INT = "int"
INST_STR = "str"

FUNC_INST = "func"

CODE_VARS = "vars"
CODE_DEL = "del"
CODE_DELALL = "all"


class Token:
    def __init__(self, type, value=None):
        self.type = type
        self.value = value
        
    def __repr__(self):
        if self.value != None: return f"{self.type} : {self.value}"
        return f"{self.type}"
