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

class BinaryOperator(Operator):
    @abstractmethod
    def apply(self, op1: float, op2: float) -> float:
        pass

class UnaryOperator(Operator):
    @abstractmethod
    def apply(self, op1: float) -> float:
        pass

class AddOperator(BinaryOperator):
    priority = 1
    symbol = '+'
    def apply(self, op1: float, op2: float) -> float:
        return op1 + op2

class SubOperator(BinaryOperator):
    priority = 1
    symbol = '-'
    def apply(self, op1: float, op2: float) -> float:
        return op1 - op2

class SubUnaryOperator(UnaryOperator):
    priority = 1
    symbol = '-'
    def apply(self, op1: float):
        return 0-op1

class MultiplyOperator(BinaryOperator):
    priority = 2
    symbol = '*'
    def apply(self, op1: float, op2: float) -> float:
        return op1 * op2

class DivideOperator(BinaryOperator):
    priority = 2
    symbol = '/'
    def apply(self, op1: float, op2: float) -> float:
        return op1 / op2

class PowerOperator(BinaryOperator):
    priority = 3
    symbol= '^'
    def apply(self, op1: float, op2: float) -> float:
        return pow(op1, op2)

class ModuloOperator(BinaryOperator):
    priority = 4
    symbol = '%'
    def apply(self, op1: float, op2: float) -> float:
        return op1 % op2

class MaxOperator(BinaryOperator):
    priority = 5
    symbol = '$'
    def apply(self, op1: float, op2: float) -> float:
        return max(op1, op2)

class MinOperator(BinaryOperator):
    priority = 5
    symbol = '&'
    def apply(self, op1: float, op2: float) -> float:
        return min(op1, op2)

class AvgOperator(BinaryOperator):
    priority = 5
    symbol = '@'
    def apply(self, op1: float, op2: float) -> float:
        return (op1+op2)/2

class TildaOperator(UnaryOperator):
    priority = 6
    symbol = '~'
    def apply(self, op1: float) -> float:
        return 0-op1

class FactorialOperator(UnaryOperator):
    priority = 6
    symbol = '!'
    def apply(self, op1: float) -> float:
        res = 1
        for i in range(2, op1+1):
            res *= i
        return res

class SignOperator(UnaryOperator):
    priority = 7
    symbol = '-'
    def apply(self, op1: float) -> float:
        return -op1

