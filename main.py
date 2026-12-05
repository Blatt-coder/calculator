from expression_syntax_error import ExpressionSyntaxError
from syntax_validator import SyntaxValidator
from expression_handler import ExpressionHandler
from tokenizer import Tokenizer

if __name__ == "__main__":
    tokenizer = Tokenizer()
    validator = SyntaxValidator()
    while True:
        try:
            expr = input("(ctrl+d to exit) \nenter the expression you wish to calculate:  ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye")  # \n because the cursor is still on the prompt line
            break

        try:
            eh = ExpressionHandler(expr)
            tokens = tokenizer.tokenize(expr)
            validator.validate(tokens)
            print(eh.evaluate(tokens))
        except (ExpressionSyntaxError, ValueError, ZeroDivisionError, OverflowError) as e:
            print(f"Error: {e}")