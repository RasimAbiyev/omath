---
title: Gradient descent
exercises:
  - q: "f(x) = x^2, start x0 = 3, learning rate 0.1. What is x after ONE gradient descent step?"
    kind: number
    a: "2.4"
    hint: "f'(x) = 2x. New x = x0 - lr * f'(x0)."
    solution: "3 - 0.1*6 = 2.4."
  - q: "f(x) = (x-4)^2, start x0 = 0, learning rate 0.25. x after one step?"
    kind: number
    a: "2"
    hint: "f'(x) = 2(x-4), so f'(0) = -8."
    solution: "0 - 0.25*(-8) = 2."
  - q: "Find the exact minimizer of f(x) = x^2 - 6x + 5."
    kind: number
    a: "3"
    hint: "Set f'(x) = 0."
    solution: "2x - 6 = 0, so x = 3."
---
# Gradient descent

**Optimization** = find the input that makes a function as small (or large) as possible. Training every neural network is an optimization problem.

## The idea
The derivative `f'(x)` points uphill. To go downhill, step the opposite way:

```
x_new = x_old - lr * f'(x_old)
```
`lr` (learning rate) is the step size. Too big: you overshoot. Too small: you crawl.

## Example
`f(x) = x^2`, `x0 = 3`, `lr = 0.1`: `x1 = 3 - 0.1*6 = 2.4`, then `1.92`, `1.536`, ... heading to the minimum at 0.

## Exact minimum
For smooth functions the minimum satisfies `f'(x) = 0` (check the second derivative `f''(x) > 0` to confirm it is a minimum). Gradient descent is for when solving `f'(x) = 0` by hand is impossible.

Many variables: replace `f'` by the **gradient** (vector of partial derivatives).
