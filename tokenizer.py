class Tokenizer:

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

    def tokenize(self, expression: str) -> list:
        """
        Split the expression into tokens.
        Digits and '.' are collected into one number token.
        Whitespace is not a token, but it ends the current number,
        so '3 4' gives two numbers ['3', '4'] instead of '34'.
        tokens[0] is None (start marker, used to resolve '-').
        """
        tokens = [None]
        num_buffer = ""
        for char in expression:
            if char.isdigit() or char == '.':
                num_buffer += char
                continue
            if num_buffer:
                tokens.append(num_buffer)
                num_buffer = ""
            if not char.isspace():
                tokens.append(char)
        if num_buffer:
            tokens.append(num_buffer)

        return tokens
