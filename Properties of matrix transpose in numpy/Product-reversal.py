# (AB)^T = B^T A^T
# Multiplying a real matrix A by its transpose A^T in either order, AA^T or A^T A always produces a square, symmetric, positive semi-definite matrix.

import numpy as np

a = np.array([[2, 4, 6], [2, 5, 7], [4, 7, 2]])
b = np.array([[8, 4, 3], [2, 7, 1], [9, 1, 9]])

def productrev ():
    ab = a * b
    abt = np.transpose(ab)
    at = np.transpose(a)
    bt = np.transpose(b)
    
    ba = at * bt
    
    if abt.shape == ba.shape:
        print("Both are same...")
        print(abt)
        print(ba)
    else:
        print("Both are not same...")
productrev()