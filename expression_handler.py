import stack
import operators as ops

class ExpressionParser:
    # Every symbol that maps to exactly one operator
    OPERATORS = {
        '+': ops.AddOperator(),
        '*': ops.MultiplyOperator(),
        '/': ops.DivideOperator(),
        '^': ops.PowerOperator(),
        '%': ops.ModuloOperator(),
        '$': ops.MaxOperator(),
        '&': ops.MinOperator(),
        '@': ops.AvgOperator(),
        '~': ops.TildaOperator(),
        '!': ops.FactorialOperator(),
    }

    def __init__(self, expression: str):
        self.expression = expression
        self.tokens = []
        self.operand_stack = stack.Stack()
        self.operator_stack = stack.Stack()



    @staticmethod
    def is_number(token: str) -> bool:
        try:
            float(token)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_operator(token: str, prev_token: str) -> ops.Operator:
        if token == '-':
            if prev_token is None or prev_token == '(':
                return ops.SubUnaryOperator()
            if prev_token is not None and (
                    ExpressionParser.is_number(prev_token) or prev_token in (')', '!')
            ):
                return ops.SubOperator()
            return ops.SignOperator()
        op = ExpressionParser.OPERATORS.get(token)
        if op is None:
            raise ValueError(f"Unknown operator: '{token}'")
        return op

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