from abc import ABC, abstractmethod

class Operator(ABC):
    @property
    @abstractmethod
    def priority(self) -> int:
        pass

    @property
    @abstractmethod
    def symbol(self) -> str:
        pass

    def _validate_numbers(self, *args):
        for arg in args:
            if not isinstance(arg, (int, float)) or isinstance(arg, bool):
                raise TypeError(f"Operator '{self.symbol}' requires numbers, got {type(arg).__name__}")

class BinaryOperator(Operator):
    def apply(self, op1: float, op2: float) -> float:
        self._validate_numbers(op1, op2)
        return self._calculate(op1, op2)

    @abstractmethod
    def _calculate(self, op1: float, op2: float) -> float:
        pass

class UnaryOperator(Operator):
    def apply(self, op1: float) -> float:
        self._validate_numbers(op1)
        return self._calculate(op1)

    @abstractmethod
    def _calculate(self, op1: float) -> float:
        pass

class AddOperator(BinaryOperator):
    priority = 1
    symbol = '+'
    def _calculate(self, op1: float, op2: float) -> float:
        return op1 + op2

class SubOperator(BinaryOperator):
    priority = 1
    symbol = '-'
    def _calculate(self, op1: float, op2: float) -> float:
        return op1 - op2

class SubUnaryOperator(UnaryOperator):
    priority = 1
    symbol = '-'
    def _calculate(self, op1: float) -> float:
        return 0-op1

class MultiplyOperator(BinaryOperator):
    priority = 2
    symbol = '*'
    def _calculate(self, op1: float, op2: float) -> float:
        return op1 * op2

class DivideOperator(BinaryOperator):
    priority = 2
    symbol = '/'
    def _calculate(self, op1: float, op2: float) -> float:
        if op2 == 0:
            raise ZeroDivisionError(f"Cannot apply {self.symbol} with a zero divisor")
        return op1 / op2

class PowerOperator(BinaryOperator):
    priority = 3
    symbol= '^'
    def _calculate(self, op1: float, op2: float) -> float:
        if op1 < 0 and op2 != int(op2):
            raise ValueError(f"Cannot apply {self.symbol}: negative base with fractional exponent")
        return pow(op1, op2)

class ModuloOperator(BinaryOperator):
    priority = 4
    symbol = '%'
    def _calculate(self, op1: float, op2: float) -> float:
        if op2 == 0:
            raise ZeroDivisionError(f"Cannot apply {self.symbol} with a zero divisor")
        return op1 % op2

class MaxOperator(BinaryOperator):
    priority = 5
    symbol = '$'
    def _calculate(self, op1: float, op2: float) -> float:
        return max(op1, op2)

class MinOperator(BinaryOperator):
    priority = 5
    symbol = '&'
    def _calculate(self, op1: float, op2: float) -> float:
        return min(op1, op2)

class AvgOperator(BinaryOperator):
    priority = 5
    symbol = '@'
    def _calculate(self, op1: float, op2: float) -> float:
        return (op1+op2)/2

class TildaOperator(UnaryOperator):
    priority = 6
    symbol = '~'
    def _calculate(self, op1: float) -> float:
        return 0-op1

class FactorialOperator(UnaryOperator):
    priority = 6
    symbol = '!'
    def _calculate(self, op1: float) -> float:
        if op1 < 0 or op1 != int(op1):
            raise ValueError(f"Factorial requires a non-negative integer, got {op1}")
        res = 1
        for i in range(2, int(op1)+1):
            res *= i
        return res

class SignOperator(UnaryOperator):
    priority = 7
    symbol = '-'
    def _calculate(self, op1: float) -> float:
        return 0-op1

