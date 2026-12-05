import stack
import operators as ops

class Evaluator:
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
                    Evaluator.is_number(prev_token) or prev_token in (')', '!')
            ):
                return ops.SubOperator()
            return ops.SignOperator()
        op = Evaluator.OPERATORS.get(token)
        if op is None:
            raise ValueError(f"token '{token}' is not recognized")
        else:
            return op


    def calc(self, op, operand_stack):
        """
        1. checks which type of operator we are calculating (Unary/Binary)
        2. pops operands from operands stack, calculates using the method from operator
        3. pushes the result back into the operands stack/
        """
        if isinstance (op, ops.UnaryOperator):
            res = op.apply(operand_stack.pop())
            operand_stack.push(res)
        else:
            num1 = operand_stack.pop()
            num2 = operand_stack.pop()
            res = op.apply(num2, num1)
            operand_stack.push(res)

    def should_pop(self, cur_op, operator_stack) -> bool:
        """Should the operator on top of the stack be applied before cur_op?"""
        if operator_stack.empty():
            return False
        top = operator_stack.top()
        if top == '(':
            return False
        if top.priority > cur_op.priority:
            return True
        return top.priority == cur_op.priority and cur_op.associativity == 'left'

    def evaluate(self, tokens: list) -> float:
        operator_stack = stack.Stack()
        operand_stack = stack.Stack()
        for i in range(1, len(tokens)):
            token = tokens[i]
            if Evaluator.is_number(token):
                value = float(token)
                if abs(value) == float('inf'):
                    raise OverflowError(f"number '{token[:15]}...' is too large")
                operand_stack.push(value)
            elif token == '(':
                operator_stack.push(token)
            elif token == ')':
                while operator_stack.top() != '(':
                    self.calc(operator_stack.pop(), operand_stack)
                operator_stack.pop()  # discard the '('
            else:
                cur_op = Evaluator.get_operator(token, tokens[i - 1])
                if isinstance(cur_op, ops.UnaryOperator) and not cur_op.is_postfix:
                    operator_stack.push(cur_op)  # prefix: operand not read yet
                else:
                    while self.should_pop(cur_op, operator_stack):
                        self.calc(operator_stack.pop(), operand_stack)
                    if isinstance(cur_op, ops.UnaryOperator):
                        self.calc(cur_op, operand_stack)  # postfix: apply right away
                    else:
                        operator_stack.push(cur_op)  # binary

        while not operator_stack.empty():
            self.calc(operator_stack.pop(), operand_stack)

        return operand_stack.pop()


