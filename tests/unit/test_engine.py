import unittest
from src.engine import tokenize, evaluate, Token, TokenType

class TestTokenizer(unittest.TestCase):
    def test_tokenize_integer(self):
        tokens = tokenize("123")
        self.assertEqual(len(tokens), 1)
        self.assertEqual(tokens[0].type, TokenType.NUMBER)
        self.assertEqual(tokens[0].value, 123.0)

    def test_tokenize_operators(self):
        expr = "+ - * /"
        tokens = tokenize(expr)
        self.assertEqual(len(tokens), 4)
        self.assertEqual(tokens[0].type, TokenType.OPERATOR)
        self.assertEqual(tokens[0].value, "+")
        self.assertEqual(tokens[1].type, TokenType.OPERATOR)
        self.assertEqual(tokens[1].value, "-")
        self.assertEqual(tokens[2].type, TokenType.OPERATOR)
        self.assertEqual(tokens[2].value, "*")
        self.assertEqual(tokens[3].type, TokenType.OPERATOR)
        self.assertEqual(tokens[3].value, "/")

    def test_tokenize_expression(self):
        expr = "10 + 20"
        tokens = tokenize(expr)
        self.assertEqual(len(tokens), 3)
        self.assertEqual(tokens[0].value, 10.0)
        self.assertEqual(tokens[1].value, "+")
        self.assertEqual(tokens[2].value, 20.0)

    def test_ignore_whitespace(self):
        expr = "  1   +   1  "
        tokens = tokenize(expr)
        self.assertEqual(len(tokens), 3)
        self.assertEqual(tokens[0].value, 1.0)
        self.assertEqual(tokens[1].value, "+")
        self.assertEqual(tokens[2].value, 1.0)

class TestEvaluator(unittest.TestCase):
    def test_evaluate_simple_addition(self):
        self.assertEqual(evaluate("1 + 1"), 2.0)

    def test_evaluate_simple_subtraction(self):
        self.assertEqual(evaluate("10 - 4"), 6.0)

    def test_evaluate_simple_multiplication(self):
        self.assertEqual(evaluate("3 * 5"), 15.0)

    def test_evaluate_simple_division(self):
        self.assertEqual(evaluate("20 / 4"), 5.0)

    def test_evaluate_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14.0)
        self.assertEqual(evaluate("10 + 20 / 2"), 20.0)

    def test_evaluate_decimals(self):
        self.assertEqual(evaluate("2.5 + 2.5"), 5.0)
        self.assertAlmostEqual(evaluate("10 / 3"), 3.3333333333333335)

    def test_evaluate_division_by_zero(self):
        with self.assertRaises(ValueError) as cm:
            evaluate("1 / 0")
        self.assertIn("Division by zero", str(cm.exception))

    def test_evaluate_invalid_character(self):
        with self.assertRaises(ValueError) as cm:
            evaluate("1 + a")
        self.assertIn("Invalid character", str(cm.exception))
