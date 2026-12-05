from expression_syntax_error import ExpressionSyntaxError

class SyntaxValidator:
    START = "start"
    NUMBER = "number"
    OPEN = "("
    CLOSE = ")"
    BINARY = "binary"
    UNARY_MINUS = "unary minus"
    TILDA = "~"
    FACTORIAL = "!"
    END = "end"
    BINARY_SYMBOLS = {'+', '*', '/', '^', '%', '$', '&', '@'}

    # categories that finish an operand: a '-' after these is binary
    OPERAND_END = {NUMBER, CLOSE, FACTORIAL}

    # categories that can begin an operand
    OPERAND_START = {NUMBER, OPEN, UNARY_MINUS, TILDA}

    # which categories may follow each category
    ALLOWED_AFTER = {
        START: OPERAND_START,
        OPEN: OPERAND_START,
        BINARY: OPERAND_START,
        UNARY_MINUS: {NUMBER, OPEN, UNARY_MINUS},
        TILDA: {NUMBER, OPEN, UNARY_MINUS},
        NUMBER: {BINARY, CLOSE, FACTORIAL, END},
        CLOSE: {BINARY, CLOSE, FACTORIAL, END},
        FACTORIAL: {BINARY, CLOSE, FACTORIAL, END},
    }

    def _classify(self, token: str, prev_cat: str) -> str:
        """Returns the token's category. Raises on unknown or malformed tokens."""
        if token[0].isdigit() or token[0] == '.':
            if token.count('.') > 1 or not any(c.isdigit() for c in token):
                raise ExpressionSyntaxError(f"'{token}' is not a valid number")
            return self.NUMBER
        if token == '(':
            return self.OPEN
        if token == ')':
            return self.CLOSE
        if token == '-':
            return self.BINARY if prev_cat in self.OPERAND_END else self.UNARY_MINUS
        if token == '~':
            return self.TILDA
        if token == '!':
            return self.FACTORIAL
        if token in self.BINARY_SYMBOLS:
            return self.BINARY
        if token in '[]{}':
            raise ExpressionSyntaxError(f"'{token}': only round parentheses are allowed")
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
        """Raises ExpressionSyntaxError if the tokens break a grammar rule."""
        tokens = [t for t in tokens if t is not None]
        if not tokens:
            raise ExpressionSyntaxError("empty expression")

        prev_cat, prev_tok = self.START, None
        depth = 0  # open parentheses not yet closed

        for pos, token in enumerate(tokens, start=1):
            cat = self._classify(token, prev_cat)

            if cat == self.CLOSE and prev_cat == self.OPEN:
                raise ExpressionSyntaxError(f"empty parentheses (token {pos})")
            if cat not in self.ALLOWED_AFTER[prev_cat]:
                raise ExpressionSyntaxError(
                    f"'{token}' can't come after {self._describe(prev_cat, prev_tok)} (token {pos})"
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
                f"expression can't end with {self._describe(prev_cat, prev_tok)}"
            )
        if depth > 0:
            raise ExpressionSyntaxError(f"{depth} unmatched '('")
