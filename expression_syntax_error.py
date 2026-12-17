class ExpressionSyntaxError(Exception):
    """Custom exception raised for expression syntax error scenarios."""

    def __init__(self, message):
        self.message = message
        super().__init__(self.message)
