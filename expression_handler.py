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
    def is_operator(token: str, prev_token: str) -> ops.Operator:
        """
        check whether a token is an operator using the classes operators dict
        performs separate checks if token is '-' to ensure correct operator
        returns if check was positive and the operator type
        """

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
            raise ValueError(f"token '{token}' is not recognized")
        else:
            return op

    def calc(self, op):
        """
        1. checks which type of operator we are calculating (Unary/Binary)
        2. pops operands from operands stack, calculates using the method from operator
        3. pushes the result back into the operands stack/
        """
        if op is ops.UnaryOperator:
            res = op.apply(self.operand_stack.pop())
            self.operand_stack.push(res)
        elif op is ops.BinaryOperator:
            num1 = self.operand_stack.pop()
            num2 = self.operand_stack.pop()
            res = op.apply(num2, num1)
            self.operand_stack.push(res)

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

    def evaluate(self, tokens:list) -> float:
        for i in range(1, len(tokens)):
            if ExpressionParser.is_number(tokens[i]): #check if current token is operand
                self.operand_stack.push(float(tokens[i]))
            elif tokens[i] == '(':
                self.operator_stack.push(tokens[i])
            elif tokens[i] == ')':
                op = self.operator_stack.pop()
                self.calc(op)
            else:
                cur_op = ExpressionParser.OPERATORS.get(tokens[i], tokens[i-1])
                if cur_op is not None:
                    while not self.operator_stack.empty() and self.operator_stack.top().priority >= cur_op.priority:
                        op = self.operator_stack.pop()
                        self.calc(op)
                    self.operator_stack.push(cur_op)
        while not self.operator_stack.empty():
            op = self.operator_stack.pop()
            if op != '(':
                self.calc(op)

        return self.operand_stack.pop()

expr = input("enter the expression you wish to calculate: ")
ep = ExpressionParser(expr)
print(ep.tokenize(expr))
print(ep.evaluate(ep.tokens))