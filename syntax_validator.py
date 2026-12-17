import operators as ops
from expression_syntax_error import ExpressionSyntaxError
from operator_registry import OperatorRegistry


class SyntaxValidator:
    # Token categories. The grammar is defined in terms of these, not of
    # specific symbols, so new operators fit in without changing it.
    START = "start"
    NUMBER = "number"
    OPEN = "("
    CLOSE = ")"
    BINARY = "binary"
    UNARY_MINUS = "unary minus"
    PREFIX = "prefix"
    POSTFIX = "postfix"
    END = "end"

    # categories that can begin an operand
    OPERAND_START = {NUMBER, OPEN, UNARY_MINUS, PREFIX}

    # which categories may follow each category
    ALLOWED_AFTER = {
        START: OPERAND_START,
        OPEN: OPERAND_START,
        BINARY: OPERAND_START,
        UNARY_MINUS: {NUMBER, OPEN, UNARY_MINUS},
        PREFIX: {NUMBER, OPEN, UNARY_MINUS},
        NUMBER: {BINARY, CLOSE, POSTFIX, END},
        CLOSE: {BINARY, CLOSE, POSTFIX, END},
        POSTFIX: {BINARY, CLOSE, POSTFIX, END},
    }

    def __init__(self, registry: OperatorRegistry):
        self.registry = registry

    def _classify(self, token: str, prev_tok) -> str:
        """Returns the token's category.
        Raises on unknown or malformed tokens."""
        if token[0].isdigit() or token[0] == '.':
            if token.count('.') > 1 or not any(c.isdigit() for c in token):
                raise ExpressionSyntaxError(f"'{token}' is not a valid number")
            return self.NUMBER
        if token == '(':
            return self.OPEN
        if token == ')':
            return self.CLOSE
        try:
            op = self.registry.get(token, prev_tok)
        except ValueError:
            op = None
        if op is not None:
            if isinstance(op, ops.BinaryOperator):
                return self.BINARY
            if isinstance(op, ops.UnaryOperator) and op.is_postfix:
                return self.POSTFIX
            if self.registry.is_unary_minus(op):
                return self.UNARY_MINUS
            return self.PREFIX
        if token in '[]{}':
            raise ExpressionSyntaxError(f"'{token}': "
                                        f"only round parentheses are allowed")
        raise ExpressionSyntaxError(f"unknown character '{token}'")

    def _describe(self, cat: str, token: str) -> str:
        """Readable name of a token, for error messages."""
        if cat == self.START:
            return "the start of the expression"
        if cat == self.BINARY:
            return f"the binary operator '{token}'"
        if cat == self.UNARY_MINUS:
            return "a unary minus"
        if cat == self.NUMBER:
            return f"the number '{token}'"
        return f"'{token}'"

    def validate(self, tokens: list) -> None:
        """
        Raise ExpressionSyntaxError if the tokens break a grammar rule.
        Checks, in order: that the expression isn't empty, that every
        token is a known symbol or a well-formed number, that each token
        may follow the one before it, that parentheses are balanced and
        never empty, and that the expression doesn't end with an operator.
        Args:
            tokens: Tokens from Tokenizer.tokenize. A leading None (start
                marker) is ignored.
        Raises:
            ExpressionSyntaxError: Describes the first rule broken and
                the token's position.
        """
        tokens = [t for t in tokens if t is not None]
        if not tokens:
            raise ExpressionSyntaxError("empty expression")

        prev_cat, prev_tok = self.START, None
        depth = 0  # open parentheses not yet closed

        for pos, token in enumerate(tokens, start=1):
            cat = self._classify(token, prev_tok)

            if cat == self.CLOSE and prev_cat == self.OPEN:
                raise ExpressionSyntaxError(f"empty parentheses (token {pos})")
            if cat not in self.ALLOWED_AFTER[prev_cat]:
                raise ExpressionSyntaxError(
                    f"'{token}' can't come after "
                    f"{self._describe(prev_cat, prev_tok)} (token {pos})"
                )

            if cat == self.OPEN:
                depth += 1
            elif cat == self.CLOSE:
                depth -= 1
                if depth < 0:
                    raise ExpressionSyntaxError(f"unmatched ')' (token {pos})")

            prev_cat, prev_tok = cat, token

        if self.END not in self.ALLOWED_AFTER[prev_cat]:
            raise ExpressionSyntaxError(
                f"expression can't end with"
                f" {self._describe(prev_cat, prev_tok)}"
            )
        if depth > 0:
            raise ExpressionSyntaxError(f"{depth} unmatched '('")
