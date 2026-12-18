from calculator import Calculator
from expression_syntax_error import ExpressionSyntaxError
from syntax_validator import SyntaxValidator
from expression_handler import Evaluator
from tokenizer import Tokenizer
import operators as ops
from operator_registry import OperatorRegistry


def build_registry() -> OperatorRegistry:
    """The only place in the project that lists the operators."""
    return OperatorRegistry(
        operators=[
            ops.AddOperator(), ops.MultiplyOperator(), ops.DivideOperator(),
            ops.PowerOperator(), ops.ModuloOperator(), ops.MaxOperator(),
            ops.MinOperator(), ops.AvgOperator(), ops.TildaOperator(),
            ops.FactorialOperator(), ops.DigitSumOperator()
        ],
        binary_minus=ops.SubOperator(),
        unary_minus=ops.SubUnaryOperator(),
        sign_minus=ops.SignOperator(),
    )


if __name__ == "__main__":
    """builds all parts required for calculation"""
    registry = build_registry()
    tokenizer = Tokenizer()
    validator = SyntaxValidator(registry)
    evaluator = Evaluator(registry)
    calculator = Calculator(tokenizer, evaluator, validator)
    while True:
        try:
            expr = input("(ctrl+d to exit) "
                         "\nenter the expression you wish to calculate:  ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye")
            # \n because the cursor is still on the prompt line
            break

        try:
            print(calculator.calculate(expr))
        except ExpressionSyntaxError as e:
            print(f"Syntax error: {e}")
        except (ValueError, ZeroDivisionError, OverflowError) as e:
            print(f"Math error: {e}")
