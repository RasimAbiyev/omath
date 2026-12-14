---
title: Vectors and dot product
exercises:
  - q: "Compute [1,2,3] + [4,5,6]. Answer as a list."
    a: "[5,7,9]"
    hint: "Add matching entries."
    solution: "[1+4, 2+5, 3+6]."
  - q: "Compute the dot product of [1,2,3] and [4,5,6]."
    kind: number
    a: "32"
    hint: "Multiply matching entries, then add everything."
    solution: "1*4 + 2*5 + 3*6 = 32."
  - q: "What is the length (norm) of [3,4]?"
    kind: number
    a: "5"
    hint: "sqrt(3^2 + 4^2)."
    solution: "sqrt(9 + 16) = 5."
---
# Vectors and the dot product

A **vector** is an ordered list of numbers, e.g. `[3, 4]`. Geometrically: an arrow from the origin to the point (3, 4).

## Operations
- **Addition**: add matching entries. `[1,2] + [3,4] = [4,6]`
- **Scalar multiple**: `2*[1,2] = [2,4]`
- **Dot product**: `[a1,a2,a3] . [b1,b2,b3] = a1*b1 + a2*b2 + a3*b3` (a single number)
- **Length (norm)**: `|v| = sqrt(v . v)`

## Why the dot product matters
`a . b = |a| |b| cos(theta)`, where theta is the angle between them. So:
- `a . b = 0` means the vectors are **perpendicular**.
- It measures how much two vectors "point the same way". This idea powers projections, least squares, and machine learning.
