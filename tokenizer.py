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
        1. remove white space
        2. separate expression into tokens
        3. make sure tokens regard the whole operand number,
        not separate digits
        """
        tokens = []
        expression = ''.join(expression.split())
        num_buffer = ""
        tokens.append(None)
        # make tokens[0] None to later enable unary sub check
        for char in expression:
            if char.isdigit() or char == '.':
                num_buffer += char
            else:
                if num_buffer:
                    tokens.append(num_buffer)
                    num_buffer = ""
                tokens.append(char)
        if num_buffer:
            tokens.append(num_buffer)

        return tokens
