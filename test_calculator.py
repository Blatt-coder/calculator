
import pytest

from calculator import Calculator
from expression_handler import Evaluator
from syntax_validator import SyntaxValidator
from expression_syntax_error import ExpressionSyntaxError
from tokenizer import Tokenizer
from main import build_registry

registry = build_registry()
calculator = Calculator(Tokenizer(),
                        Evaluator(registry), SyntaxValidator(registry))


"""file contains unit tests of all sorts"""


def calculate(expression):
    return calculator.calculate(expression)


# 1. Invalid inputs (5)
def test_two_binary_operators_in_a_row():
    with pytest.raises(ExpressionSyntaxError):
        calculate("3^*2")


def test_random_string():
    with pytest.raises(ExpressionSyntaxError):
        calculate("hello")


def test_empty_input():
    with pytest.raises(ExpressionSyntaxError):
        calculate("")


def test_only_spaces_and_tabs():
    with pytest.raises(ExpressionSyntaxError):
        calculate("   \t  \t ")


def test_forbidden_symbol():
    with pytest.raises(ExpressionSyntaxError):
        calculate("5 ? 2")


# 2. Simple expressions (15)
def test_basic_arithmetic():
    assert calculate("2+3") == 5
    assert calculate("7-4") == 3
    assert calculate("3*4") == 12
    assert calculate("8/2") == 4


def test_power_and_modulo():
    assert calculate("2^3") == 8
    assert calculate("10%3") == 1


def test_max_min_average():
    assert calculate("3$5") == 5
    assert calculate("3&5") == 3
    assert calculate("4@6") == 5


def test_tilde_and_factorial():
    assert calculate("~4") == -4
    assert calculate("4!") == 24
    assert calculate("0!") == 1


def test_three_kinds_of_minus():
    assert calculate("-3+5") == 2
    assert calculate("(-4)*2") == -8
    assert calculate("2*-3") == -6


# 3. Complex expressions (20), each at least 20 characters
def test_complex_examples_from_assignment():
    assert calculate("2 + --(3 + 4) * 2^2 - 6/3") == 28
    assert calculate("((2 + 3) * 4) - (6 / 2) + 5^2") == 42
    assert calculate("10 + 2 * (3 + 4) - (8 % 3)^2") == 20
    assert calculate("2 + (-2)^2 * (3 + 1)") == 18


def test_complex_priorities():
    assert calculate("2 ^ 3 ^ 2 - 100 * (4 $ 5)") == -436
    assert calculate("(5 @ 15) * 2 - 3! + ~(2 ^ 2)") == 10
    assert calculate("-2 ^ 2 + (3 & 7) * 4 - 1") == 7
    assert calculate("((1 + 2) * (3 + 4)) % 5 + 10") == 11
    assert calculate("~(3!) + 4! / (2 + 2) * 3") == 12
    assert calculate("100 / (2 ^ 2 * 5) - 3 * 2 + 1") == 0
    assert calculate("2 * -3 + 4 * --2 - (-(5))") == 7
    assert calculate("(7 - 2) ! + (8 $ 3 & 6) @ 2") == 124
    assert calculate("~-3! * 2 + 10 % 4 ^ 2") == 16
    assert calculate("(2 + 3) * (4 - 1) $ (10 & 20)") == 50
    assert calculate("5 - 3 - 2 + 8 / 4 / 2 * 3") == 3
    assert calculate("-(2 + 3) ^ 2 + ~(4 - 6) * 3") == -19


def test_complex_decimals_and_nesting():
    assert calculate("1.5 * 4 + 0.25 * 8 - 2.5 / 0.5") == 3
    assert calculate("((((2 + 3)))) * ((1 + 1) ^ 3)") == 40
    assert calculate("3 + 4 * 2 / (1 - 5) ^ 2 ^ 3") == 3.001953125
    assert calculate("(1 + 2 + 3 + 4) ! / 10 ! + 0.5") == 1.5


# 4. Edge cases - valid
def test_equal_priority():
    assert calculate("8 / 4 / 2") == 1     # left to right
    assert calculate("10 - 4 - 3") == 3    # left to right
    assert calculate("3 $ 1 & 2") == 2     # (3 $ 1) & 2
    assert calculate("2 ^ 3 ^ 2") == 64   # ^ is left to right


def test_minus_sequences():
    assert calculate("---3") == -3
    assert calculate("2 - - - 3") == -1    # 2 - (-(-3))
    assert calculate("-2 ^ 2") == -4
    assert calculate("(-2) ^ 2") == 4
    assert calculate("2 ^ -2") == 0.25


def test_unary_minus_sequences():
    assert calculate("--2^2") == 4      # -(-(2^2))
    assert calculate("--3!") == 6       # -(-(3!))
    assert calculate("-5-3*5") == -20   # second minus is subtraction


def test_tilde_with_factorial():
    assert calculate("~-3") == 3
    assert calculate("~(-3)!") == 6        # (~(-3))!
    assert calculate("-3!") == -6          # -(3!)
    assert calculate("3!!") == 720         # (3!)!


def test_nested_parentheses_and_whitespace():
    assert calculate("((((5))))") == 5
    assert calculate("((2 + (3 * (4 - 1))) * 2)") == 22
    assert calculate("  2\t+\t3  ") == 5


# 5. Edge cases - syntax errors (table from the assignment)
def test_invalid_plus():
    with pytest.raises(ExpressionSyntaxError):
        calculate("+2")
    with pytest.raises(ExpressionSyntaxError):
        calculate("2++2")
    with pytest.raises(ExpressionSyntaxError):
        calculate("2-+2")


def test_invalid_tilde():
    with pytest.raises(ExpressionSyntaxError):
        calculate("-~3")
    with pytest.raises(ExpressionSyntaxError):
        calculate("--~--3")
    with pytest.raises(ExpressionSyntaxError):
        calculate("~~3")
    with pytest.raises(ExpressionSyntaxError):
        calculate("4~@3")
    with pytest.raises(ExpressionSyntaxError):
        calculate("3~")


def test_invalid_parentheses():
    with pytest.raises(ExpressionSyntaxError):
        calculate("()")
    with pytest.raises(ExpressionSyntaxError):
        calculate("2+[3]")
    with pytest.raises(ExpressionSyntaxError):
        calculate("(3")
    with pytest.raises(ExpressionSyntaxError):
        calculate("3)")
    with pytest.raises(ExpressionSyntaxError):
        calculate("2(3)")


def test_invalid_number():
    with pytest.raises(ExpressionSyntaxError):
        calculate("1.2.3")


def test_space_between_numbers():
    with pytest.raises(ExpressionSyntaxError):
        calculate("3   4")
    with pytest.raises(ExpressionSyntaxError):
        calculate("3 .5")
    with pytest.raises(ExpressionSyntaxError):
        calculate("3. 5")
    with pytest.raises(ExpressionSyntaxError):
        calculate("1\t2")


# 6. Edge cases - math errors
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate("2/0")
    with pytest.raises(ZeroDivisionError):
        calculate("5%0")
    with pytest.raises(ZeroDivisionError):
        calculate("0^-1")


def test_invalid_factorial():
    with pytest.raises(ValueError):
        calculate("2--3!")
    with pytest.raises(ValueError):
        calculate("~--3!")
    with pytest.raises(ValueError):
        calculate("(-3)!")
    with pytest.raises(ValueError):
        calculate("2.5!")


def test_negative_base_fractional_exponent():
    with pytest.raises(ValueError):
        calculate("(-8)^(1/3)")


def test_too_large():
    with pytest.raises(OverflowError):
        calculate("171!")
    with pytest.raises(OverflowError):
        calculate("10^400")
    with pytest.raises(OverflowError):
        calculate("10^308*10")
    with pytest.raises(OverflowError):
        calculate("1" + "0" * 400)


# 7. Digit sum operator '#'
def test_digit_sum_examples_from_assignment():
    assert calculate("123#") == 6
    assert calculate("99##") == 9      # 99# = 18, 18# = 9
    assert calculate("2.3#") == 5      # the '.' is skipped
    assert calculate("-123#") == -6    # unary minus: -(123#)


def test_digit_sum_simple():
    assert calculate("0#") == 0
    assert calculate("7#") == 7
    assert calculate("100#") == 1
    assert calculate("(12+3)#") == 6
    assert calculate("10 #") == 1      # space before '#' is allowed


def test_digit_sum_priorities():
    assert calculate("123# - 1") == 5           # minus after '#' is binary
    assert calculate("4 - --123#") == -2        # sign minuses cancel
    assert calculate("4 - -(123#)") == 10       # parentheses force '#' first
    assert calculate("2 ^ 12#") == 8            # '#' before '^': 2^3
    assert calculate("12# ^ 2") == 9            # 3^2
    assert calculate("(12+3)# * 2") == 12       # '#' before '*'


def test_digit_sum_with_factorial_and_tilde():
    assert calculate("5!#") == 3                # 120# = 3
    assert calculate("123#!") == 720            # 6! = 720
    assert calculate("~(3#)") == -3
    assert calculate("~-12#") == 3              # (~-12)# = 12# = 3


def test_digit_sum_big_number():
    assert calculate("(10^20)#") == 1           # str gives '1e+20'


def test_digit_sum_complex():
    assert calculate("(99## + 123#) * 2 - 5!# @ 7") == 25
    assert calculate("-(45# + 3!#) ^ 2 + 1000#") == -224


def test_digit_sum_negative_operand():
    with pytest.raises(ValueError):
        calculate("(-123)#")
    with pytest.raises(ValueError):
        calculate("4 - -123#")      # sign minus binds first: (-123)#
    with pytest.raises(ValueError):
        calculate("~3#")            # same priority, left to right: (~3)#


def test_digit_sum_syntax_errors():
    with pytest.raises(ExpressionSyntaxError):
        calculate("#3")             # '#' comes after its operand
    with pytest.raises(ExpressionSyntaxError):
        calculate("#")
    with pytest.raises(ExpressionSyntaxError):
        calculate("3#2")            # number right after '#'
    with pytest.raises(ExpressionSyntaxError):
        calculate("3#~")            # '~' can't come after an operand
    with pytest.raises(ExpressionSyntaxError):
        calculate("(#)")
    with pytest.raises(ExpressionSyntaxError):
        calculate("2+#")


# 8. Float rounding
def test_float_noise_is_rounded():
    assert calculate("0.1 + 0.2") == 0.3
    assert calculate("1.1 * 3") == 3.3
    assert calculate("0.1 * 3 - 0.3") == 0
    assert calculate("(0.1 + 0.2)#") == 3
