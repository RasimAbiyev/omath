---
title: Derivatives I - definition and power rule
exercises:
  - q: "Differentiate x^5 with respect to x."
    a: "5*x^4"
    hint: "Power rule: bring the exponent down, subtract 1 from it."
    solution: "d/dx x^5 = 5 x^4."
  - q: "Differentiate 3x^2 + 4x - 7."
    a: "6*x + 4"
    hint: "Differentiate each term. The derivative of a constant is 0."
    solution: "6x + 4 - 0."
  - q: "What is the slope of f(x) = x^3 at x = 2? (a number)"
    kind: number
    a: "12"
    hint: "Find f'(x) first, then plug in x = 2."
    solution: "f'(x) = 3x^2, so f'(2) = 12."
---
# Derivatives I

## The idea: slope at a single point
The slope of a line is rise/run. For a curve the slope changes from point to point. The **derivative** `f'(x)` is the slope of the curve at `x`.

## Definition
```
f'(x) = lim_{h -> 0}  ( f(x + h) - f(x) ) / h
```
Take two nearby points, compute the slope of the line through them, then let the points merge.

## Rules (all follow from the definition)
| Rule | Formula |
|---|---|
| Constant | `d/dx c = 0` |
| Power | `d/dx x^n = n * x^(n-1)` |
| Constant multiple | `d/dx (c*f) = c * f'` |
| Sum | `d/dx (f + g) = f' + g'` |

## Example
`d/dx (4x^3 - 2x) = 12x^2 - 2`

Tip: see every rule applied step by step with `omath derive "4x^3 - 2x"`.
