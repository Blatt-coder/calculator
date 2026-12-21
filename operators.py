from abc import ABC, abstractmethod
# Digits kept after the decimal point.
# Floats can't store most decimals exactly,
# so 0.1+0.2 gives 0.30000000000000004
# rounding to this many places removes that noise.
# Numbers smaller than 0.00000000005 become 0.
DECIMAL_PLACES = 10


class Operator(ABC):
    @property
    @abstractmethod
    def priority(self) -> int:
        """each operator's priority level.
        e.g. priority(*) > priority(+)"""
        pass

    @property
    @abstractmethod
    def symbol(self) -> str:
        """each operator has unique symbol
        apart from the 3 minuses"""
        pass

    @property
    @abstractmethod
    def associativity(self) -> str:
        """binary operators, postfix operators ('#', '!')
         are left associative
        unary operators are usually right associative"""
        pass

    def _validate_numbers(self, *args):
        """makes sure operands are actual legal operands.
        calculator makes no use of this function, kept it
        for when I was testing separate operators"""
        for arg in args:
            if not isinstance(arg, (int, float)) or isinstance(arg, bool):
                raise TypeError(f"Operator '{self.symbol}' "
                                f"requires numbers, got {type(arg).__name__}")


class BinaryOperator(Operator):
    associativity = "left"

    def apply(self, op1: float, op2: float) -> float:
        self._validate_numbers(op1, op2)
        result = self._calculate(op1, op2)
        if abs(result) == float('inf'):
            raise OverflowError(f"Result of {self.symbol} is too large")
        return result

    @abstractmethod
    def _calculate(self, op1: float, op2: float) -> float:
        """every operator overrides this method with
        their own logic"""
        pass


class UnaryOperator(Operator):
    associativity = "right"
    is_postfix = False
    # True for operators written after their operand, e.g. 3!, 123#

    def apply(self, op1: float) -> float:
        self._validate_numbers(op1)
        return self._calculate(op1)

    @abstractmethod
    def _calculate(self, op1: float) -> float:
        """every operator overrides this method with
        their own logic"""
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
    """'-' at the start of the expression or right after '('.
     Example: -2^2 = -4"""
    associativity = "right"
    priority = 1
    symbol = '-'

    def _calculate(self, op1: float) -> float:
        return 0 - op1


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
            raise ZeroDivisionError(f"Cannot apply "
                                    f"{self.symbol} with a zero divisor")
        return op1 / op2


class PowerOperator(BinaryOperator):
    priority = 3
    symbol = '^'

    def _calculate(self, op1: float, op2: float) -> float:
        if op1 == 0 and op2 < 0:
            raise ZeroDivisionError(f"Cannot apply"
                                    f" {self.symbol}: "
                                    f"zero base with negative exponent")
        if op1 < 0 and not float(op2).is_integer():
            raise ValueError(f"Cannot apply "
                             f"{self.symbol}: "
                             f"negative base with fractional exponent")
        try:
            return pow(op1, op2)
        except OverflowError:
            raise OverflowError(f"Result of {self.symbol} is too large")


class ModuloOperator(BinaryOperator):
    priority = 4
    symbol = '%'

    def _calculate(self, op1: float, op2: float) -> float:
        if op2 == 0:
            raise ZeroDivisionError(f"Cannot apply "
                                    f"{self.symbol} with a zero divisor")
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
    associativity = "right"
    priority = 6
    symbol = '~'

    def _calculate(self, op1: float) -> float:
        return 0-op1


class FactorialOperator(UnaryOperator):
    associativity = "left"
    priority = 6
    symbol = '!'
    is_postfix = True
    MAX_INPUT = 170  # 171! is too big for a float

    def _calculate(self, op1: float) -> float:
        if op1 < 0 or not float(op1).is_integer():
            # is_integer() is False for inf/nan
            raise ValueError(f"Factorial requires a non-negative integer, "
                             f"got {op1}")
        if op1 > self.MAX_INPUT:
            raise OverflowError(f"Factorial input too large "
                                f"(max {self.MAX_INPUT}), got {op1}")
        res = 1
        for i in range(2, int(op1)+1):
            res *= i
        return float(res)


class DigitSumOperator(UnaryOperator):
    """Sum of the digits of a non-negative number, written after it."""
    associativity = "left"
    priority = 6
    symbol = '#'
    is_postfix = True

    def _calculate(self, op1: float) -> float:
        if op1 < 0:
            raise ValueError(f"{self.symbol} requires a non-negative "
                             f"number, got {op1}")
        # Big and tiny numbers are written like '1e+20'. The exponent
        # only adds zeros, so only the part before 'e' is summed.
        num = str(round(op1, DECIMAL_PLACES)).split('e')[0]
        return float(sum(int(c) for c in num if c.isdigit()))


class SignOperator(UnaryOperator):
    """'-' right after another operator.
    Example: 2*-3. Binds tighter than everything."""
    associativity = "right"
    priority = 7
    symbol = '-'

    def _calculate(self, op1: float) -> float:
        return 0 - op1
