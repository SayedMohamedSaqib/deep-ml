
import numpy as np

def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:

    row = len(a)
    col = len(a[0])

    b = np.zeros((col, row), dtype=float)

    for i in range(row):
        for j in range(col):
            b[j][i] = a[i][j]

    return b.tolist()
