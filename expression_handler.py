import stack
import operators as ops
from syntax_validator import SyntaxValidator, ExpressionSyntaxError

class ExpressionHandler:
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
        """
        checks if token is a number (operand)
        returns if check was positive
        """
        try:
            float(token)
            return True
        except ValueError:
            return False

    @staticmethod
    def get_operator(token: str, prev_token: str) -> ops.Operator:
        """
        check whether a token is an operator using the classes operators dict
        performs separate checks if token is '-' to ensure correct operator
        returns if check was positive and the operator type
        """

        if token == '-':
            if prev_token is None or prev_token == '(':
                return ops.SubUnaryOperator()
            if prev_token is not None and (
                    ExpressionHandler.is_number(prev_token) or prev_token in (')', '!')
            ):
                return ops.SubOperator()
            return ops.SignOperator()
        op = ExpressionHandler.OPERATORS.get(token)
        if op is None:
            raise ValueError(f"token '{token}' is not recognized")
        else:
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
        self.tokens.append(None) # make tokens[0] None to later enable unary sub check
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

    def calc(self, op):
        """
        1. checks which type of operator we are calculating (Unary/Binary)
        2. pops operands from operands stack, calculates using the method from operator
        3. pushes the result back into the operands stack/
        """
        if isinstance (op, ops.UnaryOperator):
            res = op.apply(self.operand_stack.pop())
            self.operand_stack.push(res)
        else:
            num1 = self.operand_stack.pop()
            num2 = self.operand_stack.pop()
            res = op.apply(num2, num1)
            self.operand_stack.push(res)

    def should_pop(self, cur_op) -> bool:
        """Should the operator on top of the stack be applied before cur_op?"""
        if self.operator_stack.empty():
            return False
        top = self.operator_stack.top()
        if top == '(':
            return False
        if top.priority > cur_op.priority:
            return True
        return top.priority == cur_op.priority and cur_op.associativity == 'left'

    def evaluate(self, tokens: list) -> float:
        for i in range(1, len(tokens)):
            token = tokens[i]
            if ExpressionHandler.is_number(token):
                self.operand_stack.push(float(token))
            elif token == '(':
                self.operator_stack.push(token)
            elif token == ')':
                while self.operator_stack.top() != '(':
                    self.calc(self.operator_stack.pop())
                self.operator_stack.pop()  # discard the '('
            else:
                cur_op = ExpressionHandler.get_operator(token, tokens[i - 1])
                if isinstance(cur_op, ops.UnaryOperator) and not cur_op.is_postfix:
                    self.operator_stack.push(cur_op)  # prefix: operand not read yet
                else:
                    while self.should_pop(cur_op):
                        self.calc(self.operator_stack.pop())
                    if isinstance(cur_op, ops.UnaryOperator):
                        self.calc(cur_op)  # postfix: apply right away
                    else:
                        self.operator_stack.push(cur_op)  # binary

        while not self.operator_stack.empty():
            self.calc(self.operator_stack.pop())

        return self.operand_stack.pop()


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