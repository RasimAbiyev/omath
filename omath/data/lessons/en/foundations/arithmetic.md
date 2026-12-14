---
title: Arithmetic, Fractions, Percentages
exercises:
  - q: "Evaluate 25 + 30 / 4 - 12 * 2"
    kind: number
    a: "8.5"
    hint: "First write in the form of a + b - c where a = 25, b = 30 / 4 and c = 12 * 2"
    solution: "25 + 7.5 - 24 = 8.5 or 25 + 15 / 2 - 24 = 25 - 24 + 15 / 2 = 1 + 15 / 2 = 2 / 2 + 15 / 2 = (2 + 15) / 2 = 17 / 2"
  - q: "Solve 16 / (1 / 4) = ?"
    a: "64"
    hint: "a / (b / c) = (a * c) / b or a * (c / b)"
    solution: "16 / (1 / 4) = (16 * 4) / 1 = 64 or 16 * (4 / 1) = 16 * 4 = 64"
  - q: "Find 25% of 16."
    a: "4"
    hint: "25 / 100 = 1 / 4. So, find 1 / 4 of 16 by multiplying 16 and 1 / 4."
    solution: "16 * (1 / 4) = 16 / 4 = 4"
---
# Arithmetic

## Definitions and Basics of Operations

There are five basic operations: Addition (+), Subtraction (-), Multiplication (*), Division (/) and Power or Exponent (^). 
Adding is like taking number of steps ahead, subtracting is like taking number of steps backwards. 
Therefore, a + b = b + a, a - b = a + (-b) = (-b) + a. 
But, a - b != b - a
If a > b, then a - b > 0 which is a positive number. 
If a = b, then a - b = 0
If a < b, then a - b < 0 which is a negative number. 
A negative number shows opposite meaning or opposite direction of any positive referance.
a + 0 = a So, a - a = 0, a + (-a) = 0, a - 0 = a, 0 - a = (-a)
0 is the neutral element of addition and subtraction.
Multiplication is like taking multiple copies of a number. 
For example if you take 4 copies of a 3 pages document, that is 4 * 3 = 12 pages in total (which is 3 + 3 + 3 + 3 = 12).
You'll also find that if you take 3 copies of a 4 pages document, that is 3 * 4 = 12 pages in total (which is 4 + 4 + 4 = 12).
Therefore, a * b = b * a
Division is like finding the number has how many of the other number.
For example: If we copied 12 pages in total and the original document is 3 pages long, then how many copies did we take?
That is, 12 / 3 = 4 copies. (12 - 3 - 3 - 3 - 3 = 0, we subtracted 4 times until we find 0)
a * 1 = 1 * a = a, a / 1 = a, a * (1 / a) = a / a = 1
1 is the neutral element of multiplication and division.
If b approaches to infinity, a / b approaches to 0 (zero).
If b = 0, then a / b = undefined. 
If a / b = c, then a / c = b and a = b * c
The reciprocal of a / b is b / a, because (a / b ) * (b / a) = 1
a ^ n means copying a number n times and multiplicating them. 
a ^ 3 = a * a * a
a ^ 1 = a (we just take 1 a and don't make any multiplications)
a ^ 0 = 1  (proof = a ^ 0 = a ^ (n - n) = (a ^ n) / (a ^ n) = 1)
(a ^ n) * (a ^ m) = a ^ (n + m)
(a ^ n) / (a ^ m) = a ^ (n - m)
a ^ (-n) = 1 / (a ^ n) (proof: a ^ (-n) = a ^ (0 - n) = (a ^ 0) / (a ^ n) = 1 / (a ^ n))

## The order of operations (PEMDAS) rule


## Example
Solve `3x + 5 = 20`

1. Subtract 5 from both sides: `3x = 15`
2. Divide both sides by 3: `x = 5`
3. Check: `3*5 + 5 = 20` ✔

## General form
`a*x + b = c`  gives  `x = (c - b) / a`  (when `a != 0`).

Tip: you can check any equation with the tool: `omath solve "3x+5=20"`
