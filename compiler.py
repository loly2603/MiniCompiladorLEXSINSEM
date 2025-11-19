import re

#Analizador Léxico
def lexer(code):
    token_spec = [
        ('NUMBER',   r'\d+'),
        ('ID',       r'[A-Za-z_ñÑáéíóúÁÉÍÓÚ]\w*'),
        ('ASSIGN',   r'='),
        ('END',      r';'),
        ('OP',       r'[+\-*/]'),
        ('SKIP',     r'[ \t]+'),
        ('NEWLINE',  r'\n'),
        ('MISMATCH', r'.'),
    ]
    tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_spec)
    tokens = []
    for match in re.finditer(tok_regex, code):
        kind = match.lastgroup
        value = match.group()
        if kind in ['SKIP', 'NEWLINE']:
            continue
        elif kind == 'MISMATCH':
            raise RuntimeError(f'Error léxico: {value}')
        tokens.append((kind, value))
    return tokens

#Analizador Sintáctico
def parser(tokens):
    pos = 0
    ast = []

    def parse_expression():
        nonlocal pos
        if pos >= len(tokens):
            raise RuntimeError("Expresión incompleta")

        if tokens[pos][0] in ['NUMBER', 'ID']:
            left = ['value', tokens[pos][1]]
            pos += 1
        else:
            raise RuntimeError(f'Error en expresión: {tokens[pos]}')

        while pos < len(tokens) and tokens[pos][0] == 'OP':
            op = tokens[pos][1]
            pos += 1
            if pos >= len(tokens) or tokens[pos][0] not in ['NUMBER', 'ID']:
                raise RuntimeError(f'Operando faltante después de {op}')
            right = ['value', tokens[pos][1]]
            pos += 1
            left = [op, left, right]

        return left

    while pos < len(tokens):
        if (pos + 2 < len(tokens) and
            tokens[pos][0] == 'ID' and
            tokens[pos+1][0] == 'ASSIGN'):
            target = tokens[pos][1]
            pos += 2
            expr = parse_expression()
            if pos >= len(tokens) or tokens[pos][0] != 'END':
                raise RuntimeError(f'Falta punto y coma en {tokens[pos]}')
            pos += 1
            ast.append(['assign', target, expr])
        else:
            raise RuntimeError(f'Error sintáctico en token {tokens[pos]}')
    return ast

#Analizador Semántico
def semantic_analysis(ast):
    symbol_table = {}

    def eval_expr(expr):
        if expr[0] == 'value':
            val = expr[1]
            if val.isdigit():
                return int(val)
            elif val in symbol_table:
                return symbol_table[val]['value']
            else:
                raise RuntimeError(f'Variable no definida: {val}')
        elif expr[0] in ['+', '-', '*', '/']:
            left = eval_expr(expr[1])
            right = eval_expr(expr[2])
            if expr[0] == '+':
                return left + right
            elif expr[0] == '-':
                return left - right
            elif expr[0] == '*':
                return left * right
            elif expr[0] == '/':
                return left // right
        else:
            raise RuntimeError(f'Expresión inválida: {expr}')

    for node in ast:
        if node[0] == 'assign':
            name = node[1]
            value = eval_expr(node[2])
            symbol_table[name] = {'type': 'int', 'value': value}
    return symbol_table

#Generador de Código Intermedio
def generate_intermediate_code(ast):
    code = []

    def expr_to_code(target, expr):
        if expr[0] == 'value':
            return [f'MOV {target}, {expr[1]}']
        elif expr[0] in ['+', '-', '*', '/']:
            left = expr[1][1]
            right = expr[2][1]
            op = {'+': 'ADD', '-': 'SUB', '*': 'MUL', '/': 'DIV'}[expr[0]]
            return [f'{op} {target}, {left}, {right}']
        else:
            return [f'MOV {target}, ???']

    for node in ast:
        if node[0] == 'assign':
            target = node[1]
            expr = node[2]
            code.extend(expr_to_code(target, expr))
    return code