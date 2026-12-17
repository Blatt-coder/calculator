import operators as ops
from tokenizer import Tokenizer


class OperatorRegistry:
    """Single source of truth for which operators exist
    and how '-' is resolved."""

    def __init__(self, operators: list, binary_minus, unary_minus, sign_minus):
        self._by_symbol = {}
        for op in operators:
            if op.symbol in self._by_symbol:
                raise ValueError(f"duplicate operator symbol '{op.symbol}'")
            self._by_symbol[op.symbol] = op

        # '-' stands for three operators, chosen by the previous token
        self._minus_symbol = binary_minus.symbol
        self._binary_minus = binary_minus
        self._unary_minus = unary_minus
        self._sign_minus = sign_minus

    def get(self, token: str, prev_token, prev_op=None) -> ops.Operator:
        """returns the operator a token stands for.
        prev_token is needed to resolve '-'"""
        if token == self._minus_symbol:
            return self._resolve_minus(prev_token, prev_op)
        op = self._by_symbol.get(token)
        if op is None:
            raise ValueError(f"token '{token}' is not recognized")
        return op

    def ends_operand(self, token) -> bool:
        """True after a number, ')'
        or a postfix operator (a following '-' is binary)"""
        if token is None:
            return False
        if Tokenizer.is_number(token) or token == ')':
            return True
        op = self._by_symbol.get(token)
        return isinstance(op, ops.UnaryOperator) and op.is_postfix

    def _resolve_minus(self, prev_token, prev_op) -> ops.Operator:
        if self.ends_operand(prev_token):
            return self._binary_minus    # 3-2
        if prev_token == self._minus_symbol and prev_op is self._unary_minus:
            return self._unary_minus
            # ---4, run of unary minuses stays unary
        if prev_token is None or prev_token == '(':
            return self._unary_minus    # -2^2, (-3)
        return self._sign_minus          # 2*-3

    def is_unary_minus(self, op: ops.Operator) -> bool:
        return op is self._unary_minus or op is self._sign_minus
