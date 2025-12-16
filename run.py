from lexor import *

def run():
    ret = []
    with open("./app.nasmpy", 'r', encoding='utf-8') as f:
        content = f.read()
    lexer = Lexer(content.lower())
    ret = lexer.code_inst()
    with open("./output.asm", "w", encoding="utf-8") as f:
        for item in ret:
            f.write(str(item) + "\n")
    return ret

run()

while True:
    r = input(">>> ")
    print(Lexer(r.lower()).code_inst())
