---
title: Matrices and multiplication
exercises:
  - q: "Compute [[1,2],[3,4]] * [[0,1],[1,0]]."
    a: "[[2,1],[4,3]]"
    hint: "Entry (i,j) = row i of the left matrix dot column j of the right matrix."
    solution: "Multiplying by this matrix swaps the columns."
  - q: "Determinant of [[1,2],[3,4]]? (a number)"
    kind: number
    a: "-2"
    hint: "For [[a,b],[c,d]] it is a*d - b*c."
    solution: "1*4 - 2*3 = -2."
  - q: "Compute [[2,0],[0,3]] * [1,1]. Answer as a list."
    a: "[2,3]"
    hint: "Row 1 dot [1,1], row 2 dot [1,1]."
    solution: "[2*1+0*1, 0*1+3*1] = [2,3]."
---
# Matrices and multiplication

A **matrix** is a rectangle of numbers. It is a machine that transforms vectors: rotate, stretch, reflect, project.

## Multiplication: rows times columns
Entry `(i, j)` of `A*B` is **row i of A dot column j of B**. A (m x n) matrix times an (n x k) matrix gives (m x k).

```
[[1,2],[3,4]] * [[5,6],[7,8]] = [[19,22],[43,50]]
```
Order matters: `A*B` is usually not `B*A`.

## Determinant (2x2)
`det [[a,b],[c,d]] = a*d - b*c`. It is the factor by which the matrix scales area. `det = 0` means the matrix squashes the plane onto a line (not invertible).

Input format in exercises: `[[1,2],[3,4]]` for matrices, `[1,2]` for vectors.
