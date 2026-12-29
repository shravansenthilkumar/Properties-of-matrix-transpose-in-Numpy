# (A + B)^T = A^T + B^T
# the transpose of a sum of matrices equals the sum of their individual transposes

import numpy as np

a = np.array([[1, 2, 2],[5, 6, 3],[4, 9, 7]])
b = np.array([[1, 4, 8],[8, 5, 7],[2, 7, 5]])

def sumrule ():
    ab = np.transpose(a + b)
    print(ab)
    
    at = np.transpose(a)
    bt = np.transpose(b)
    abss = at + bt
    print(abss)
    
    if ab.shape and abss.shape:
        print("Both satisfy")
    else:
        print("Not satisfy")
sumrule()