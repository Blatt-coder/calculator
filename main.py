from syntax_validator import ExpressionSyntaxError, SyntaxValidator
from expression_handler import ExpressionHandler

if __name__ == "__main__":
    validator = SyntaxValidator()
    while True:
        expr = input("enter the expression you wish to calculate: ")
        try:
            eh = ExpressionHandler(expr)
            tokens = eh.tokenize(expr)
            validator.validate(tokens)
            print(eh.evaluate(tokens))
        except (ExpressionSyntaxError, ValueError, ZeroDivisionError, OverflowError) as e:
            print(f"Error: {e}")
