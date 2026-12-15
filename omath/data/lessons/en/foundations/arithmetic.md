---
title: "Arithmetic, Fractions, Percentages"
exercises:
  - q: "Evaluate: 25 + 30 / 4 - 12 * 2"
    kind: number
    a: "8.5"
    hint: "First rewrite in the form of a + b - c where a = 25, b = 30 / 4, and c = 12 * 2."
    solution: "25 + 7.5 - 24 = 8.5 (or 17/2)"
  - q: "Evaluate: 16 / (1 / 4)"
    kind: number
    a: "64"
    hint: "Use a / (b / c) = (a * c) / b or a * (c / b)."
    solution: "16 / (1 / 4) = (16 * 4) / 1 = 64"
  - q: "Find 25% of 16."
    kind: number
    a: "4"
    hint: "25 / 100 = 1 / 4. Multiply 16 by 1 / 4."
    solution: "16 * (1 / 4) = 16 / 4 = 4"
---
# Arithmetic, Fractions, Percentages

## Definitions & Basics of Operations

There are five basic operations: Addition (`+`), Subtraction (`-`), Multiplication (`*`), Division (`/`), and Power or Exponent (`^`).

- **Addition and Subtraction:** Adding is like taking a number of steps forward, while subtracting is like taking a number of steps backward.
  - Therefore, `a + b = b + a`, and `a - b = a + (-b) = (-b) + a`.
  - If `a > b`, then `a - b > 0` (a positive number).
  - If `a = b`, then `a - b = 0`.
  - If `a < b`, then `a - b < 0` (a negative number).
  - A negative number represents the opposite meaning or opposite direction of any positive reference.
  - `a + 0 = a`, `a - 0 = a`, `a - a = 0`, and `a + (-a) = 0`. Here, `0` is the **additive identity** (the identity element of addition).
  - `a + b + c = (a + b) + c = a + (b + c) = (a + c) + b`

- **Multiplication:** Multiplication is like taking multiple copies of a number.
  - For example, if you make `4` copies of a `3`-page document, you get `4 * 3 = 12` pages in total (`3 + 3 + 3 + 3 = 12`).
  - Similarly, `3` copies of a `4`-page document give `3 * 4 = 12` pages (`4 + 4 + 4 = 12`).
  - Therefore, `a * b = b * a`.
  - `a * b * c = (a * b) * c = a * (b * c) = (a * c) * b`

- **Division:** Division is like finding how many times one number fits into another.
  - For example, if we copied `12` pages in total and the original document is `3` pages long, how many copies did we make? `12 / 3 = 4` copies (`12 - 3 - 3 - 3 - 3 = 0`; we subtracted `3` four times until reaching `0`).
  - `a * 1 = 1 * a = a`, `a / 1 = a`, and `a * (1 / a) = a / a = 1` (for `a != 0`). Here, `1` is the **multiplicative identity** (the identity element of multiplication).
  - As `b` approaches infinity, `a / b` approaches `0`.
  - If `b = 0`, then `a / b` is **undefined**.
  - If `a / b = c` (with `b != 0` and `c != 0`), then `a / c = b` and `a = b * c`.
  - The **reciprocal** (multiplicative inverse) of `a / b` is `b / a`, because `(a / b) * (b / a) = 1`.

- **Exponents (Powers):** `a ^ n` means multiplying `n` copies of `a` together.
  - `a ^ 3 = a * a * a`
  - `a ^ 1 = a` (we take just one `a` without multiplying)
  - `a ^ 0 = 1` for `a != 0` (proof: `a ^ 0 = a ^ (n - n) = (a ^ n) / (a ^ n) = 1`)
  - `(a ^ n) * (a ^ m) = a ^ (n + m)`
  - `(a ^ n) / (a ^ m) = a ^ (n - m)`
  - `a ^ (-n) = 1 / (a ^ n)` (proof: `a ^ (-n) = a ^ (0 - n) = (a ^ 0) / (a ^ n) = 1 / (a ^ n)`)
  - Taking the `n`-th root of a number is equivalent to raising that number to the `1 / n` power.

- **Distributive Property of Multiplication over Addition:**
  - `a * (b + c) = (a * b) + (a * c)`
  - `a * (b - c) = (a * b) - (a * c)`
  - `(a + b) * (c + d) = (a * c) + (a * d) + (b * c) + (b * d)`
  - We can reverse this process by factoring out common terms into parentheses:
  - `a * (b + c) + d * (b + c) = (a + d) * (b + c)`
  - `b * (a + d) + c * (a + d) = (b + c) * (a + d)` (Notice that this equation is the same as the one above.)
  - `(a + b) ^ 2 = (a + b) * (a + b) = (a * a) + (a * b) + (b * a) + (b * b) = (a ^ 2) + 1 * (a * b) + 1 * (a * b) + (b ^ 2) = (a ^ 2) + (1 + 1) * (a * b) + (b ^ 2) = (a ^ 2) + 2 * (a * b) + (b ^ 2)`

## The Order of Operations (PEMDAS) Rule

We use this rule when evaluating a mathematical expression that involves the 5 basic operations:

- **P (Parentheses):** First, look for parentheses and evaluate the expressions inside them.
- **E (Exponents):** Next, evaluate exponents (powers) and roots (note that an `n`-th root is the `1 / n` power).
- **M or D (Multiplication or Division):** Perform multiplications and divisions from left to right. Pay close attention to which terms are in the **numerator** and which are in the **denominator**:
  - For example, consider `a / b * c`. Here, `a` and `c` are in the numerator, while `b` is in the denominator.
  - Written using multiplication as a common operator: `a / b * c = (a / 1) * (1 / b) * (c / 1) = (a * c) / b`.
  - Another example: `a / b * c / d = (a / 1) * (1 / b) * (c / 1) * (1 / d) = (a * c) / (b * d)`
  - Another example: `a / b / c` — from left to right, divide `a` by `b`, then divide by `c`: `a / b / c = (a / b) / c = (a / b) * (1 / c) = a / (b * c)`
  - Another example: `a * b / c = (a * b) / c` or `a * (b / c)` or `(a / c) * b` — use whichever form simplifies most easily.
- **A or S (Addition or Subtraction):** Perform additions and subtractions from left to right (though you can use the **commutative property**, `a + b = b + a`, wherever it simplifies calculation).
  - For example, if you add all positive numbers first and then subtract the negative ones, the intermediate sum grows large before shrinking. Instead, you can pair a positive and a negative number to work with smaller values:
  - `180 + 190 - 170 - 30 = (180 - 170) + (190 - 30) = 10 + 160 = 170`

### Example
Evaluate `5 + 3 ^ 2 * 4 + 18 / (2 + 4) * 2 - 2 ^ (6 - 2 * 2)`:
1. First, evaluate the expressions inside parentheses: `(2 + 4) = 6` and `(6 - 2 * 2)`.
2. The second parentheses `(6 - 2 * 2)` contain both multiplication and subtraction. Give priority to multiplication (`2 * 2 = 4`), then subtract (`6 - 4 = 2`).
3. Now, rewrite the expression as: `5 + 3 ^ 2 * 4 + 18 / 6 * 2 - 2 ^ 2`
4. Next, evaluate exponents (powers): `3 ^ 2 = 3 * 3 = 9` and `2 ^ 2 = 2 * 2 = 4`.
5. Rewrite the expression as: `5 + 9 * 4 + 18 / 6 * 2 - 4`
6. Now perform multiplication and division from left to right: `9 * 4 = 36` and `18 / 6 * 2 = 3 * 2 = 6`.
7. Rewrite the expression as: `5 + 36 + 6 - 4`
8. Finally, add and subtract from left to right (or use the commutative property `a + b = b + a` if helpful—the numbers are small here, so it isn't necessary):
   - `5 + 36 = 41`
   - `41 + 6 = 47`
   - `47 - 4 = 43`

### General Tip
After resolving all existing parentheses, you can add your own parentheses around multiplication/division/exponent blocks—leaving `+` and `-` signs outside—to apply the PEMDAS rule visually.

Let's evaluate `5 + 3 ^ 2 * 4 + 18 / 6 * 2 - 2 ^ 2` again using this grouping strategy:
If we rewrite it as `5 + (3 ^ 2 * 4) + (18 / 6 * 2) - (2 ^ 2)`, we get a much clearer view of the independent terms.--

## Fractions








