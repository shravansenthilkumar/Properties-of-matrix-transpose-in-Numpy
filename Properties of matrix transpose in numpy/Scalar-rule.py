# (kA)^T = kA^T
#multiplying a matrix A by a scalar k and then transposing gives the same result as transposing A first and then multiplying by k.

import numpy as np

k = 3
a = np.array([[1, 2, 4], [3, 6, 7], [5, 6, 9]])

def scalarule ():
    ka = a * 3
    print(ka)
    kat = np.transpose(ka)
    print(kat)
scalarule ()