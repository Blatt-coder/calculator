from expression_syntax_error import ExpressionSyntaxError
from syntax_validator import SyntaxValidator
from expression_handler import Evaluator
from tokenizer import Tokenizer

class Calculator:
    def __init__(self, tokenizer: Tokenizer, evaluator: Evaluator, syntax_validator: SyntaxValidator):
        self.tokenizer = tokenizer
        self.evaluator = evaluator
        self.syntax_validator = syntax_validator

    def calculate(self, expression: str) -> float:
        tokens = self.tokenizer.tokenize(expression)
        self.syntax_validator.validate(tokens)
        return self.evaluator.evaluate(tokens)


