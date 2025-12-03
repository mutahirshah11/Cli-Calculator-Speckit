from enum import Enum, auto
from dataclasses import dataclass
from typing import Union, List

class TokenType(Enum):
    NUMBER = auto()
    OPERATOR = auto()
    LPAREN = auto()
    RPAREN = auto()
    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: Union[str, float, None] = None

def tokenize(expression: str) -> List[Token]:
    tokens = []
    i = 0
    while i < len(expression):
        char = expression[i]
        
        if char.isspace():
            i += 1
            continue
            
        if char.isdigit() or char == '.':
            num_str = char
            i += 1
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                num_str += expression[i]
                i += 1
            try:
                tokens.append(Token(TokenType.NUMBER, float(num_str)))
            except ValueError:
                raise ValueError(f"Invalid number: {num_str}")
            continue
            
        if char in "+-*/":
            tokens.append(Token(TokenType.OPERATOR, char))
            i += 1
            continue
            
        # Temporary error for unknown characters until US3
        raise ValueError(f"Invalid character: {char}")
        
    return tokens

def evaluate(expression: str) -> float:
    tokens = tokenize(expression)
    rpn = shunting_yard(tokens)
    return calculate_rpn(rpn)

def shunting_yard(tokens: List[Token]) -> List[Token]:
    output = []
    operators = []
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    
    for token in tokens:
        if token.type == TokenType.NUMBER:
            output.append(token)
        elif token.type == TokenType.OPERATOR:
            while (operators and operators[-1].type == TokenType.OPERATOR and
                   precedence.get(operators[-1].value, 0) >= precedence.get(token.value, 0)):
                output.append(operators.pop())
            operators.append(token)
        elif token.type == TokenType.LPAREN:
            operators.append(token)
        elif token.type == TokenType.RPAREN:
            while operators and operators[-1].type != TokenType.LPAREN:
                output.append(operators.pop())
            if operators and operators[-1].type == TokenType.LPAREN:
                operators.pop() # Pop LPAREN
                
    while operators:
        output.append(operators.pop())
        
    return output

def calculate_rpn(rpn: List[Token]) -> float:
    stack = []
    for token in rpn:
        if token.type == TokenType.NUMBER:
            stack.append(token.value)
        elif token.type == TokenType.OPERATOR:
            if len(stack) < 2:
                raise ValueError("Invalid expression")
            b = stack.pop()
            a = stack.pop()
            if token.value == '+':
                stack.append(a + b)
            elif token.value == '-':
                stack.append(a - b)
            elif token.value == '*':
                stack.append(a * b)
            elif token.value == '/':
                if b == 0:
                     raise ValueError("Division by zero")
                stack.append(a / b)
                
    if len(stack) != 1:
        raise ValueError("Invalid expression")
        
    return stack[0]
