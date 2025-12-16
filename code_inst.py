import json
from lexor import *
from Tokens import * 
import re

data_sec = 1
text_sec = 2
bss_sec = 13
start_fun = 3

def rcode_inst(self):
    global start_fun
    arr = self.make_Token()
    print(arr)
    j = 0
    buffer = 1
    res = ["section .data", "section .text", "start:", "\tjmp $ ","print:",
           "\tlodsb","\tcmp al, 0","\tje .done","\tmov ah, 0x0E","\tint 0x10",
           "\tjmp print","\t.done:","\t\tret", "section .bss", "align 16",
           "buffer: resb 256"]
    if len(arr) <= 4:
        return res
    if (arr[0].type == TT_LTB and
        arr[1].value == "org" and
        arr[2].value == 0 and
        arr[3].value == "x" and
        arr[4].type == TT_INT and
        arr[5].type == TT_RTB):
        res.insert(0, f"[org 0x{arr[4].value}]")
        j = 6
        for i in range(len(arr)):
            if i > 6 and j < len(arr) -1:
                com = arr[j]
                if len(arr) > j + 2:
                    if (arr[j].value == "var" and
                        arr[j+1].type == CHAR and
                        arr[j+2].type == EQUAL):
                        buffer = data_sec + 1
                        comIN = compile_var_input(j, arr, self)
                        var_line = ""
                        if comIN[0] == "dw":
                            var_line = f'{arr[j+1].value} {comIN[0]} "{comIN[1]}"'
                        else:
                            var_line = f'{arr[j+1].value} {comIN[0]} {comIN[1]}'
                        res.insert(buffer, var_line)
                        j += comIN[2]
                        print("g: ", comIN[2])
                    elif arr[j].value == "print":
                        if arr[j+1].type == TT_RB and arr[j+3].type == TT_LB:
                            buffer = start_fun + 1
                            res.insert(buffer, f'\tmov si, {arr[j+2].value}')
                            res.insert(buffer + 1, f'\tcall print')
                            add_text()
                            add_text()
                            j += 2
                    
                j += 1
    else:
        print("error")
    return res


def compile_var_input(j, arr, self):
    resu = ['', '', 0]
    com_type = arr[j+3].type
    com_value = arr[j+3].value
    if com_type == STR_I:
        resu[0] = "dw"
        resu[1] += com_value
        resu[2] = 4
    elif com_type == TT_INT or com_type == TT_FLOAT:
        if len(arr) >= j+4:
            if arr[j+4].type not in [TT_DIV, TT_MUL, TT_MINES, TT_PLUSE]:
                resu[0] = "db"
                resu[1] = com_value
                resu[2] = 4
            else:
                if len(arr) >= j+5:
                    if arr[j+5].type in [TT_INT, TT_FLOAT]:
                        rus = retype_fint(arr, j, 3)
                        rus2 = retype_fint(arr, j, 5)
                        v = 0
                        signal = arr[j+4].type
                        if signal == TT_DIV:
                            v = rus / rus2
                        if signal == TT_MUL:
                            v = rus * rus2
                        if signal == TT_MINES:
                            v = rus - rus2
                        if signal == TT_PLUSE:
                            v = rus + rus2
                        resu[0] = "db"
                        resu[1] = v
                        resu[2] = 6
                    else:
                        resu[0] = "db"
                        resu[1] = com_value
                        resu[2] = 4 
                else:
                    resu[0] = "db"
                    resu[1] = com_value
                    resu[2] = 4 
        else:
            resu[0] = "db"
            resu[1] = com_value
            resu[2] = 4
    elif com_type == CHAR:
        if len(arr) > j+5 and arr[j+5].type == CHAR:
            if arr[j+4].type in [TT_DIV, TT_MUL, TT_MINES, TT_PLUSE]:
                r1 = compile_vrab(arr, j, 3, self)
                r2 = compile_vrab(arr, j, 5, self)
                if r1 != None and r2 != None:
                    r1 = find_type(r1)
                    r2 = find_type(r2)
                    if (type(r1) == int or type(r1) == float) and (type(r2) == int or type(r2) == float):
                        signal = arr[j+4].type
                        if signal == TT_DIV:
                            v = r1 / r2
                        if signal == TT_MUL:
                            v = r1 * r2
                        if signal == TT_MINES:
                            v = r1 - r2
                        if signal == TT_PLUSE:
                            v = r1 + r2
                        resu[0] = 'db'
                        resu[1] = v
                        resu[2] = 6
                    else:
                        signal = arr[j+4].type
                        if signal == TT_PLUSE:
                            r1 = str(r1)
                            r2 = str(r2)
                            v = r1 + r2
                        resu[0] = 'dw'
                        resu[1] = v
                        resu[2] = 6
        else:
            r1 = compile_vrab(arr, j, 3, self)
            r1 = find_type(r1)
            ty = type(r1)
            if ty in [int, float]:
                resu[0] = 'db'
            else:
                resu[0] = 'dw'
            resu[1] = r1
            resu[2] = 4
    self.vars[str(arr[j+1].value)] = re.sub(r'\\.', '', str(find_type(resu[1]))).strip('"')
    self.save_vars()
    add_data()
    return resu

def compile_vrab(arr, j, f, self):
    dirc = self.vars
    token = arr[j+f]
    if token.type == CHAR:
        var_name = token.value
        return dirc.get(var_name)
    return None

def find_type(char):
    try:
        return int(char)
    except:
        pass
    try:
        return float(char)
    except:
        pass
    return char

def retype_fint(arr, j, f):
    num = arr[j+f]
    r = 0
    if num.type == TT_INT:
        r = int(num.value)
    if num.type == TT_FLOAT:
        r = float(num.value)
    return r


def add_data():
    global bss_sec, data_sec, text_sec, start_fun
    bss_sec += 1
    text_sec += 1
    start_fun += 1
    return
def add_text():
    global bss_sec, data_sec, text_sec
    bss_sec += 1
    return

def add_bss():
    global bss_sec, data_sec, text_sec
    return
    