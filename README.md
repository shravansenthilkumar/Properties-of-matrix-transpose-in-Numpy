# Properties of Matrix Transpose in NumPy

This guide demonstrates common matrix-transpose properties with NumPy. For a 2-D matrix `A`, its transpose `A.T` swaps rows and columns: the element at row `i`, column `j` becomes the element at row `j`, column `i`.

## Setup

```python
import numpy as np

A = np.array([[1, 2, 3],
              [4, 5, 6]])

print(A)
# [[1 2 3]
#  [4 5 6]]

print(A.T)
# [[1 4]
#  [2 5]
#  [3 6]]

print(A.shape)    # (2, 3)
print(A.T.shape)  # (3, 2)
```

For 2-D arrays, `A.T` and `np.transpose(A)` both transpose the matrix.

## Transpose properties

### 1. Transposing twice returns the original matrix

`(A.T).T == A`

```python
np.array_equal(A.T.T, A)  # True
```

### 2. Transpose distributes over addition and subtraction

`(A + B).T == A.T + B.T`

```python
B = np.array([[6, 5, 4],
              [3, 2, 1]])

np.array_equal((A + B).T, A.T + B.T)  # True
np.array_equal((A - B).T, A.T - B.T)  # True
```

`A` and `B` must have the same shape for these examples.

### 3. A scalar factor stays unchanged

`(cA).T == cA.T`

```python
c = 3
np.array_equal((c * A).T, c * A.T)  # True
```

### 4. Transpose reverses the order of a matrix product

`(AB).T == B.T @ A.T`

```python
X = np.array([[1, 2, 3],
              [4, 5, 6]])
Y = np.array([[1, 2],
              [3, 4],
              [5, 6]])

np.array_equal((X @ Y).T, Y.T @ X.T)  # True
```

The `@` operator performs matrix multiplication. The dimensions must be compatible (`X` has 3 columns and `Y` has 3 rows).

### 5. Symmetric matrices equal their transpose

A matrix is symmetric when `A == A.T`. For a real square matrix, this means its entries mirror across the main diagonal.

```python
S = np.array([[1, 2],
              [2, 5]])

np.array_equal(S, S.T)  # True
```

## Choosing axes with `np.transpose`

For arrays with more than two dimensions, transposition reorders axes. The default reverses all axes; pass an axis order explicitly when you need a specific arrangement.

```python
cube = np.zeros((2, 3, 4))

cube_t = np.transpose(cube, axes=(1, 0, 2))
print(cube_t.shape)  # (3, 2, 4)
```

## NumPy notes

- A 1-D array has no row/column orientation, so `.T` does not change it. Use `v[:, np.newaxis]` for a column-shaped 2-D array or `v[np.newaxis, :]` for a row-shaped one.
- `.T` does not take an `axes` argument. Use `np.transpose(array, axes=...)` to specify axis order.
- A transpose commonly returns a view rather than copying all the data. If you need independent data, use `A.T.copy()`.
- For complex arrays, `.T` only swaps axes; it does not conjugate values. Use `A.conj().T` for the conjugate transpose.
