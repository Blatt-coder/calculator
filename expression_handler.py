import stack
class ExpressionParser:
    def __init__(self, expression: str):
        self.expression = expression
        self.tokens = []
        self.operand_stack = stack.Stack()
        self.operator_stack = stack.Stack()

    @staticmethod
    def is_number(s: str) -> bool:
        try:
            float(s)
            return True
        except ValueError:
            return False

    def tokenize(self, expression: str) -> list:
        """
        1. remove white space
        2. separate expression into tokens
        3. make sure tokens regard the whole operand number,
        not separate digits
        """
        expression = expression.replace(' ', '')
        num_buffer = ""
        for char in expression:
            if char.isdigit() or char == '.':
                num_buffer += char
            else:
                if num_buffer:
                    self.tokens.append(num_buffer)
                    num_buffer = ""
                self.tokens.append(char)
        if num_buffer:
            self.tokens.append(num_buffer)

        return self.tokens

    # def evaluate(self, tokens:list) -> float:
    #     for token in tokens:
    #         if token.isdigit() or token == '.':


ep = ExpressionParser("3+23+8.77*^^-+1234")
print(ep.tokens)
ep.tokens = ep.tokenize(ep.expression)
print(ep.tokens)