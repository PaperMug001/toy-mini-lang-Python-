from lexar_mll import Lexar
from parser_mll import Parser
from interpreter_mll import Interpreter

code = r"""
"""

# open the file
file_path = 'main.mll'
with open(file_path,'r') as file:
    code = file.read()

# 
lex = Lexar(code)
tokens = lex.tokinize()
parser = Parser(tokens)
ast = parser.parse()

inter = Interpreter(ast)
inter.evalute()