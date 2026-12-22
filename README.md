# My Calculator Project
# Calculator

A command-line calculator written in Python. It reads a mathematical
expression, checks its syntax and prints the result. Invalid input never
crashes the program: it prints a syntax error or a math error instead.

## Running

Requires Python 3.14.

```
python main.py
```

Type an expression and press Enter. Press Ctrl+D (or Ctrl+C) to exit.

```
enter the expression you wish to calculate:  2 + -(3 + 4) * 2
-12.0
enter the expression you wish to calculate:  2 */ 3
Syntax error: '/' can't come after the binary operator '*' (token 3)
enter the expression you wish to calculate:  2 / 0
Math error: Cannot apply / with a zero divisor
```

## Tests

```
pip install -r requirements.txt
python -m pytest
```

## Operators

A higher priority is calculated first. Operators with the same priority are
calculated from left to right.

| Operator | Symbol | Form | Priority | Type |
|---|---|---|---|---|
| Addition | `+` | `X+Y` | 1 | binary |
| Subtraction | `-` | `X-Y` | 1 | binary |
| Multiplication | `*` | `X*Y` | 2 | binary |
| Division | `/` | `X/Y` | 2 | binary |
| Power | `^` | `X^Y` | 3 | binary |
| Modulo | `%` | `X%Y` | 4 | binary |
| Maximum | `$` | `X$Y` | 5 | binary |
| Minimum | `&` | `X&Y` | 5 | binary |
| Average | `@` | `X@Y` | 5 | binary |
| Negation | `~` | `~X` | 6 | unary, prefix |
| Factorial | `!` | `X!` | 6 | unary, postfix |
| Digit sum | `#` | `X#` | 6 | unary, postfix |

Round parentheses `( )` group a sub-expression. Spaces and tabs are allowed
anywhere except inside a number: `3 4` is a syntax error, not `34`.
Numbers may be written as `.5` or `5.`.

### The three kinds of minus

The same `-` symbol means three different things, depending on what comes
before it:

| Kind | Where | Priority | Examples |
|---|---|---|---|
| Subtraction | after a number, `)` or a postfix operator | 1 | `2-3 = -1` |
| Unary minus | at the start of the expression or right after `(` | 1 | `-2^2 = -4`, `--2^2 = 4`, `-3! = -6` |
| Sign minus | right after any other operator | 7 | `2+-2^2 = 6`, `2*-(3+4) = -14`, `2---3 = -1` |

The sign minus binds to its operand before any other operator, so
`2+-2^2` is `2+((-2)^2)`. The unary minus is applied after the other
operators, so `-2^2` is `-(2^2)`.

`+` is binary only: `+2` and `2-+2` are syntax errors.

### Digit sum `#`

Adds up the digits of a non-negative number. The decimal point is
skipped.

```
123#  = 6          (1+2+3)
99##  = 9          (99# = 18, 18# = 9)
2.3#  = 5
-123# = -6         (unary minus is applied after #: -(123#))
```

`#` of a negative number is a math error, for example `(-123)#` and
`4 - -123#`. In the second, the sign minus binds first, so `#` gets -123.

### Negation `~` and factorial `!`

`~` and `!` have the same priority, so they are calculated in the order
they appear: `~-3! = 6`, because `~(-3) = 3` and `3! = 6`. `~3!` is a math
error, because `~3 = -3` and a negative number has no factorial.
`~` can't follow another `~`, and a unary minus can't be followed by `~`.

## Errors

**Syntax errors** (the expression isn't valid):
empty input, unknown characters, square or curly brackets, unbalanced or
empty parentheses, two binary operators in a row, an operator in the wrong
place, and a number with more than one decimal point.

**Math errors** (the expression is valid but the result is undefined):
division or modulo by zero, a factorial of a negative or non-integer number,
a digit sum of a negative number, zero to a negative power, a negative base
with a fractional exponent, and results too large for a float.

## Project structure

| File | Responsibility |
|---|---|
| `main.py` | input loop, error messages, `build_registry()` (the list of operators) |
| `calculator.py` | runs the three stages: tokenize, validate, evaluate |
| `tokenizer.py` | splits the input into numbers and symbols |
| `syntax_validator.py` | checks which kind of token may follow which |
| `expression_handler.py` | evaluates the tokens with an operator stack and an operand stack |
| `operator_registry.py` | maps each symbol to its operator and decides which kind each `-` is |
| `operators.py` | one class per operator, with its symbol, priority and calculation |
| `stack.py` | stack used by the evaluator |
| `expression_syntax_error.py` | the exception raised for syntax errors |
| `test_calculator.py` | pytest tests |

### Adding an operator

1. Add a class in `operators.py` that inherits from `BinaryOperator` or
   `UnaryOperator` and sets `symbol`, `priority`, `associativity`,
   `is_postfix` (unary operators only) and `_calculate`.
2. Add it to the list in `build_registry()` in `main.py`.

The tokenizer, validator and evaluator work with operator categories, not
specific symbols, so they don't need to change.

## Design decisions and known limitations

- **No float  rounding**, Floats can't store most decimals exactly, so
  `0.1+0.2` gives `0.30000000000000004`. Results are deliberately not
  rounded: rounding would hide this noise, but it would also change correct
  results, for example by turning very small numbers into 0 or cutting long
  decimals. Keeping Python's full float precision gives the user the most
  accurate result a float allows. One side effect is that `#` also sums the
  noise digits, so `(0.1+0.2)#` gives 7.
- **`0^0 = 1`**, following Python's convention.
- **Unary minus and `$ & @ %`.** The unary minus has priority 1, so
  `-3@2` is `-(3@2) = -2.5`, not `(-3)@2`.
