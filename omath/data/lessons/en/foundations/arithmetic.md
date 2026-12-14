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

* **Addition and Subtraction:** Adding is like taking a number of steps forward, while subtracting is like taking a number of steps backward.
  * Therefore, `a + b = b + a`, and `a - b = a + (-b) = (-b) + a`.
  * If `a > b`, then `a - b > 0` (a positive number).
  * If `a = b`, then `a - b = 0`.
  * If `a < b`, then `a - b < 0` (a negative number).
  * A negative number represents the opposite meaning or opposite direction of any positive reference.
  * `a + 0 = a`, `a - 0 = a`, `a - a = 0`, and `a + (-a) = 0`. Here, `0` is the **additive identity** (the identity element of addition).

* **Multiplication:** Multiplication is like taking multiple copies of a number.
  * For example, if you make `4` copies of a `3`-page document, you get `4 * 3 = 12` pages in total (`3 + 3 + 3 + 3 = 12`).
  * Similarly, `3` copies of a `4`-page document give `3 * 4 = 12` pages (`4 + 4 + 4 = 12`).
  * Therefore, `a * b = b * a`.

* **Division:** Division is like finding how many times one number fits into another.
  * For example, if we copied `12` pages in total and the original document is `3` pages long, how many copies did we make? `12 / 3 = 4` copies (`12 - 3 - 3 - 3 - 3 = 0`; we subtracted `3` four times until reaching `0`).
  * `a * 1 = 1 * a = a`, `a / 1 = a`, and `a * (1 / a) = a / a = 1` (for `a != 0`). Here, `1` is the **multiplicative identity** (the identity element of multiplication).
  * As `b` approaches infinity, `a / b` approaches `0`.
  * If `b = 0`, then `a / b` is **undefined**.
  * If `a / b = c` (with `b != 0` and `c != 0`), then `a / c = b` and `a = b * c`.
  * The **reciprocal** (multiplicative inverse) of `a / b` is `b / a`, because `(a / b) * (b / a) = 1`.

* **Exponents (Powers):** `a ^ n` means multiplying `n` copies of `a` together.
  * `a ^ 3 = a * a * a`
  * `a ^ 1 = a` (we take just one `a` without multiplying)
  * `a ^ 0 = 1` for `a != 0` (proof: `a ^ 0 = a ^ (n - n) = (a ^ n) / (a ^ n) = 1`)
  * `(a ^ n) * (a ^ m) = a ^ (n + m)`
  * `(a ^ n) / (a ^ m) = a ^ (n - m)`
  * `a ^ (-n) = 1 / (a ^ n)` (proof: `a ^ (-n) = a ^ (0 - n) = (a ^ 0) / (a ^ n) = 1 / (a ^ n)`)

## The Order of Operations (PEMDAS) rule



## Example
Solve `3x + 5 = 20`

1. Subtract 5 from both sides: `3x = 15`
2. Divide both sides by 3: `x = 5`
3. Check: `3*5 + 5 = 20` ✔

## General form
`a*x + b = c`  gives  `x = (c - b) / a`  (when `a != 0`).

Tip: you can check any equation with the tool: `omath solve "3x+5=20"`
