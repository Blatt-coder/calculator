import stack
import operators as ops
from operator_registry import OperatorRegistry
from tokenizer import Tokenizer


class Evaluator:

    def __init__(self, registry: OperatorRegistry):
        self.registry = registry

    def _calc(self, op, operand_stack):
        """
        1. checks which type of operator we are _calculating (Unary/Binary)
        2. pops operands from operands stack,
        _calculates using the method from operator
        3. pushes the result back into the operands stack/
        """
        if isinstance(op, ops.UnaryOperator):
            res = op.apply(operand_stack.pop())
            operand_stack.push(res)
        else:
            num1 = operand_stack.pop()
            num2 = operand_stack.pop()
            res = op.apply(num2, num1)
            operand_stack.push(res)

    def _should_pop(self, cur_op, operator_stack) -> bool:
        """Should the operator on top of the stack be applied before cur_op?
        Only if priority is bigger, or if same priority but cur_op is left
        associative"""
        if operator_stack.empty():
            return False
        top = operator_stack.top()
        if top == '(':
            return False
        if top.priority > cur_op.priority:
            return True
        return (top.priority == cur_op.priority
                and cur_op.associativity == 'left')

    def evaluate(self, tokens: list) -> float:
        """
            Evaluate a tokenized infix expression and return its value.
            Uses two stacks: one for operands (numbers) and one for operators
            and '('. Tokens are read left to right:
                - Number: pushed onto the operand stack.
                - '(': pushed onto the operator stack.
                - ')': operators are applied until the matching '(' is reached,
                  and the '(' is discarded.
                - Prefix unary operator (unary minus, sign minus, '~'): pushed
                  without applying anything,
                  since its operand hasn't been read.
                - Binary or postfix operator:
                  first applies every stacked operator
                  that binds at least as tightly (see _should_pop). A binary
                  operator is then pushed; a postfix operator ('!', '#')
                  is applied immediately,
                  since its operand is already on the stack.
            When the tokens run out, the remaining operators are applied and
            the single value left on the operand stack is the result.
            Args:
                    tokens: Tokens from Tokenizer.tokenize, already checked by
                        SyntaxValidator. tokens[0] is None
                        (start marker) and is skipped.

            Returns:
                    The value of the expression.

            Raises:
                    OverflowError: A number or a result is too large
                    for a float.
                    ZeroDivisionError: Division, modulo or power by zero.
                    ValueError: A mathematically undefined operation,
                    such as the factorial of a negative number
                    or a non-integer.
        """
        operator_stack = stack.Stack()
        operand_stack = stack.Stack()
        prev_op = None  # last operator read, needed to resolve '-'
        for i in range(1, len(tokens)):
            token = tokens[i]
            if Tokenizer.is_number(token):
                value = float(token)
                if abs(value) == float('inf'):
                    raise OverflowError(f"number "
                                        f"'{token[:15]}...' is too large")
                operand_stack.push(value)
            elif token == '(':
                operator_stack.push(token)
            elif token == ')':
                while operator_stack.top() != '(':
                    self._calc(operator_stack.pop(), operand_stack)
                operator_stack.pop()  # discard the '('
            else:
                cur_op = self.registry.get(token, tokens[i - 1], prev_op)
                prev_op = cur_op
                if (isinstance(cur_op, ops.UnaryOperator)
                        and not cur_op.is_postfix):
                    operator_stack.push(cur_op)  # prefix: operand not read yet
                else:
                    while self._should_pop(cur_op, operator_stack):
                        self._calc(operator_stack.pop(), operand_stack)
                    if isinstance(cur_op, ops.UnaryOperator):
                        self._calc(cur_op, operand_stack)
                        # postfix: apply right away
                    else:
                        operator_stack.push(cur_op)  # binary

        while not operator_stack.empty():
            self._calc(operator_stack.pop(), operand_stack)

        return operand_stack.pop()
