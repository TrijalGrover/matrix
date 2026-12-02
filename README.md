# Matrix Class
A Python program that uses object-oriented programming to implement a matrix class

## Overview

This project implements a matrix class in Python using object-oriented programming. It supports operations for basic matrix arithmetic such as addition, subtraction and scalar multiplication.

It also supports operations such as equality comparisons, matrix multiplication and finding the determinant of a matrix.

## Features

This class supports the following operations:

- Equality and inequality comparisons
- Matrix addition and subtraction
- Scalar multiplication
- Matrix multiplication
- Calculating the determinant of a matrix (up to matrices of dimensions 3x3)

## Mathematical Theory

Two matrices of equal dimensions $i\times j$ are be represented by $\mathbf{A}$ and $\mathbf{B}$, as shown below:

$$
\mathbf{A} = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1j} \\
a_{21} & a_{22} & \cdots & a_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} & a_{i2} & \cdots & a_{ij}
\end{bmatrix}
\qquad
\mathbf{B} = \begin{bmatrix}
b_{11} & b_{12} & \cdots & b_{1j} \\
b_{21} & b_{22} & \cdots & b_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
b_{i1} & b_{i2} & \cdots & b_{ij}
\end{bmatrix}
$$

### Equality of Matrices

Two matrices are said to be equal if they have the same dimensions and all of their corresponding elements are equal.

Consider two matrices $\mathbf{P}$ and $\mathbf{Q}$ of dimensions $2\times 2$ both. They can be represented as:

$$
\mathbf{P} = \begin{bmatrix}
p_{11} & p_{12} \\
p_{21} & p_{22} \end{bmatrix}
\qquad
\mathbf{Q} = \begin{bmatrix}
q_{11} & q_{12} \\
q_{21} & q_{22} \end{bmatrix}
$$

If $p_{11} = q_{11}$, $p_{12} = q_{12}$, $p_{21} = q_{21}$ and $p_{22} = q_{22}$ then $\mathbf{P} = \mathbf{Q}$.

---

### Matrix Addition and Subtraction

Two matrices of equal dimensions ($i\times j$) can be added or subtracted by combining their corresponding elements. Let these matrices be $\mathbf{A}$ and $\mathbf{B}$. Then, these operations are represented by the following equations:

$$
\mathbf{A} + \mathbf{B} = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1j} \\
a_{21} & a_{22} & \cdots & a_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} & a_{i2} & \cdots & a_{ij}
\end{bmatrix} + \begin{bmatrix}
b_{11} & b_{12} & \cdots & b_{1j} \\
b_{21} & b_{22} & \cdots & b_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
b_{i1} & b_{i2} & \cdots & b_{ij}
\end{bmatrix} = \begin{bmatrix}
a_{11} + b_{11} & a_{12} + b_{12} & \cdots & a_{1j} + b_{1j} \\
a_{21} + b_{21} & a_{22} + b_{22} & \cdots & a_{2j} + b_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} + b_{i1} & a_{i2} + b_{i2} & \cdots & a_{ij} + b_{ij}
\end{bmatrix}
$$

$$
\mathbf{A} - \mathbf{B} = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1j} \\
a_{21} & a_{22} & \cdots & a_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} & a_{i2} & \cdots & a_{ij}
\end{bmatrix} - \begin{bmatrix}
b_{11} & b_{12} & \cdots & b_{1j} \\
b_{21} & b_{22} & \cdots & b_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
b_{i1} & b_{i2} & \cdots & b_{ij}
\end{bmatrix} = \begin{bmatrix}
a_{11} - b_{11} & a_{12} - b_{12} & \cdots & a_{1j} - b_{1j} \\
a_{21} - b_{21} & a_{22} - b_{22} & \cdots & a_{2j} - b_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} - b_{i1} & a_{i2} - b_{i2} & \cdots & a_{ij} - b_{ij}
\end{bmatrix}
$$

> [!NOTE]
> Matrix addition and subtraction are only possible for matrices of equal dimensions.

---

### Scalar Multiplication

A matrix $\mathbf{A}$ can be multiplied by some scalar $k$, resulting in a new matrix whose elements are each multiplied by $k$. This operation is represented in the following equation:

$$
k\mathbf{A} = k\begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1j} \\
a_{21} & a_{22} & \cdots & a_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
a_{i1} & a_{i2} & \cdots & a_{ij}
\end{bmatrix} = 
\begin{bmatrix}
k\cdot a_{11} & k\cdot a_{12} & \cdots & k\cdot a_{1j} \\
k\cdot a_{21} & k\cdot a_{22} & \cdots & k\cdot a_{2j} \\
\vdots & \vdots & \ddots & \vdots \\
k\cdot a_{i1} & k\cdot a_{i2} & \cdots & k\cdot a_{ij}
\end{bmatrix}
$$

---

### Matrix Multiplication

Two matrices can be multiplied if the number of columns in the first matrix is equal to the number of rows in the second matrix. The resulting matrix would have the same number of rows as the first matrix and the same number of columns as the second matrix.

Each element of the resulting matrix is obtained by multiplying the corresponding elements of a row and column from the two matrices, then adding the products together. This is repeated for every combination of rows and columns.

Consider two matrices $\mathbf{P}$ and $\mathbf{Q}$ of dimensions $2\times 3$ and $3\times 2$ respectively. They can be represented as:

$$
\mathbf{P} = \begin{bmatrix}
p_{11} & p_{12} & p_{13} \\
p_{21} & p_{22} & p_{23} \end{bmatrix}
\qquad
\mathbf{Q} = \begin{bmatrix}
q_{11} & q_{12} \\
q_{21} & q_{22} \\
q_{31} & q_{32} \end{bmatrix}
$$

The matrix multiplication operation is then represented by the following equations:

$$
\mathbf{PQ} = \begin{bmatrix}
p_{11}q_{11} + p_{12}q_{21} + p_{13}q_{31} & p_{11}q_{12} + p_{12}q_{22} + p_{13}q_{32} \\
p_{21}q_{11} + p_{22}q_{21} + p_{23}q_{31} & p_{21}q_{12} + p_{22}q_{22} + p_{23}q_{32} \end{bmatrix}
\qquad \text{(A } 2\times 2 \text{ matrix)}
$$

$$
\mathbf{QP} = \begin{bmatrix}
q_{11}p_{11} + q_{12}p_{21} & q_{11}p_{12} + q_{12}p_{22} & q_{11}p_{13} + q_{12}p_{23} \\
q_{21}p_{11} + q_{22}p_{21} & q_{21}p_{12} + q_{22}p_{22} & q_{21}p_{13} + q_{22}p_{23} \\
q_{31}p_{11} + q_{32}p_{21} & q_{31}p_{12} + q_{32}p_{22} & q_{31}p_{13} + q_{32}p_{23} \end{bmatrix}
\qquad \text{(A } 3\times 3 \text{ matrix)}
$$

From this example, it's clear that matrix multiplication is not always commutative, i.e., $\mathbf{PQ} \neq \mathbf{QP}$.

> [!NOTE]
> For the matrices $\mathbf{X}$ and $\mathbf{Y}$ of dimensions $i\times j$ and $m\times n$ respectively, $\mathbf{XY}$ is only defined when $j = m$, and $\mathbf{YX}$ is only defined when $n = i$. <br>
> It is possible for only $\mathbf{XY}$ to be defined, but not $\mathbf{YX}$. <br>
> Matrix multiplication is not always commutative; it is possible that $\mathbf{XY} \neq \mathbf{YX}$.

---

### Determinants

Determinants are only defined for square matrices, i.e., matrices that have the same number of rows and columns.

#### Determinant of a $1\times 1$ Matrix

The determinant of a $1\times 1$ matrix is equal to its single element.

Consider the $1\times 1$ matrix $\mathbf{X}$. This can be represented as:

$$
\mathbf{X} = \begin{bmatrix}
x_{11} \end{bmatrix}
$$

The determinant of $\mathbf{X}$ is:

$$
\det(\mathbf{X}) = \begin{vmatrix} x_{11} \end{vmatrix} = x_{11}
$$

#### Determinant of a $2\times 2$ Matrix

Consider the $2\times 2$ matrix $\mathbf{Y}$. This can be represented as:

$$
\mathbf{Y} = \begin{bmatrix}
y_{11} & y_{12} \\
y_{21} & y_{22} \end{bmatrix}
$$

The determinant of $\mathbf{Y}$ is given by:

$$
\det(\mathbf{Y}) = \begin{vmatrix}
y_{11} & y_{12} \\
y_{21} & y_{22} \end{vmatrix} = y_{11}y_{22} - y_{12}y_{21}
$$

#### Determinant of a $3\times 3$ Matrix

Consider the $3\times 3$ matrix $\mathbf{Z}$. This can be represented as:

$$
\mathbf{Z} = \begin{bmatrix}
z_{11} & z_{12} & z_{13} \\
z_{21} & z_{22} & z_{23} \\
z_{31} & z_{32} & z_{33} \end{bmatrix}
$$

The determinant of $\mathbf{Z}$ is given by:

$$
\det(\mathbf{Z}) = \begin{vmatrix}
z_{11} & z_{12} & z_{13} \\
z_{21} & z_{22} & z_{23} \\
z_{31} & z_{32} & z_{33} \end{vmatrix} = z_{11}(z_{22}z_{33} - z_{23}z_{32}) - z_{12}(z_{21}z_{33} - z_{23}z_{31}) + z_{13}(z_{21}z_{32} - z_{22}z_{31})
$$

## Usage

### Creating Matrices

Matrices can be created by calling `matrix()` in two different ways. Both methods require passing the dimensions of the matrix as an argument.

`matrix()` takes two arguments. The first argument specifies the dimensions of the matrix, whereas the second argument (optional) specifies the elements to be inserted into that matrix.

The expected format for the dimensions of the matrix is `"[integer]x[integer]"`, e.g., `"2x3"`. Its type is `str`.

**Method One**

If no second argument is passed, the program will prompt the user to enter their own values for each element.

#### Example

```python
from matrix import matrix

A = matrix("2x2")

print(A)
```

#### Output

```text
Enter matrix value for position (1, 1): 2
Enter matrix value for position (1, 2): 3
Enter matrix value for position (2, 1): 4
Enter matrix value for position (2, 2): 5
| 2 3 |
| 4 5 |
```

**Method Two**

If a second argument is passed, the program will automatically assign the provided values to the elements of the matrix.

The expected format for this argument is `{(i, j): integer}`, e.g., `{(1, 1): 2, (1, 2): 3}`. Its type is `dict`. `i` and `j` respectively represent the row and column to which the values are assigned. They must be positive integers greater than 0.

#### Example

```python
from matrix import matrix

A = matrix("2x2", {(1, 1): 2, (1, 2): 3, (2, 1): 4, (2, 2): 5})

print(A)
```

#### Output

```text
| 2 3 |
| 4 5 |
```

> [!NOTE]
> When creating a matrix, its dimensions must be positive integers greater than 0. Otherwise, the program will terminate.

---

### Performing Equality Operations

Matrices can be compared for equality by simply using the `==` and `!=` operators in Python.

#### Example

```python
from matrix import matrix

A = matrix("2x2", {(1, 1): 2, (1, 2): 3, (2, 1): 4, (2, 2): 5})
B = matrix("2x2", {(1, 1): 2, (1, 2): 3, (2, 1): 4, (2, 2): 5})
C = matrix("2x2", {(1, 1): 5, (1, 2): -3, (2, 1): 4.5, (2, 2): -2})

print(A == B)
print(B == C)
print(A != B)
print(B != C)
```

#### Output

```text
True
False
False
True
```

---

### Adding and Subtracting Matrices

Matrices can be added and subtracted by simply using the `+` and `-` operators in Python.

#### Example

```python
from matrix import matrix

A = matrix("2x2", {(1, 1): 2, (1, 2): 3, (2, 1): 4, (2, 2): 5})
B = matrix("2x2", {(1, 1): 5, (1, 2): -3, (2, 1): 4, (2, 2): -2})

print(A + B)
print("----------")
print(A - B)
print("----------")
print(B - A)
```

#### Output

```text
| 7 0 |
| 8 3 |
----------
| -3 6 |
| 0 7 |
----------
| 3 -6 |
| 0 -7 |
```

---

### Scalar Multiplication

Matrices can be multiplied by a scalar by simply using the `*` operator in Python.

#### Example

```python
from matrix import matrix

A = matrix("2x2", {(1, 1): 2, (1, 2): 3, (2, 1): 1, (2, 2): 3})

print(2 * A)
print("----------")
print(A * -3) # scalars can be multiplied on either side of a matrix
```

#### Output

```text
| 4 6 |
| 2 6 |
----------
| -6 -9 |
| -3 -9 |
```

---

### Matrix Multiplication

Two matrices can be multiplied by simply using the `*` operator in Python. 

#### Example

```python
from matrix import matrix

A = matrix("2x3", {(1, 1): 2, (1, 2): 3, (1, 3): 1, (2, 1): 4, (2, 2): 5, (2, 3): 2})
B = matrix("3x4", {(1, 1): 5, (1, 2): -3, (1, 3): 2, (1, 4): 1, (2, 1): 4, (2, 2): -2, (2, 3): 6, (2, 4): 3, (3, 1): 3, (3, 2): 6, (3, 3): 1, (3, 4): -4})

print(A * B)
print("----------")
print(B * A)
```

#### Output

```text
| 25 -6 23 7 |
| 46 -10 40 11 |
----------
Matrix multiplication is not possible on these matrices!
None
```

> [!NOTE]
> The number of columns in the first matrix must be equal to the number of rows in the second matrix. Otherwise, the program will print a warning and return `None`.
> Matrix multiplication is not always commutative, as demonstrated above.

---

### Determinants

The determinant of a matrix can be calculated by using the `det()` method.

####  Example

```python
from matrix import matrix

A = matrix("3x3", {(1, 1): 2, (1, 2): 3, (1, 3): 1, (2, 1): 4, (2, 2): 5, (2, 3): 2, (3, 1): 6, (3, 2): 1, (3, 3): 3})
B = matrix("2x3", {(1, 1): 2, (1, 2): 3, (1, 3): 1, (2, 1): 4, (2, 2): 5, (2, 3): 2})
C = matrix("4x4", {(1, 1): 2, (1, 2): 3, (1, 3): 1, (1, 4): 4, (2, 1): 5, (2, 2): 2, (2, 3): 6, (2, 4): 1, (3, 1): 3, (3, 2): 7, (3, 3): 2, (3, 4): 5, (4, 1): 1, (4, 2): 4, (4, 3): 3, (4, 4): 6})

print(A.det())
print(B.det())
print(C.det())
```

#### Output

```text
0
The determinant can only be determined for square matrices!
None
Determinant operations aren't supported for matrices with dimensions larger than (3 x 3)!
None
```

> [!NOTE]
> The `det()` method only supports matrices of dimensions up to $3\times 3$. If a larger matrix is used, the method will print a warning and return `None`.
> If a non-square matrix is used, the method will print a warning and return `None`.
