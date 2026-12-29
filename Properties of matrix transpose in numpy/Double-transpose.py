# ((A^T)^T = A
# Transposing a matrix twice gives you back the exact original matrix.

import numpy as np 

a = np.array([[2, 2, 5],[3, 6, 8],[1, 5, 9]])

def doubletranspose ():
    at = np.transpose(a)
    att = np.transpose(at)
    print(att)
    if att.shape == a.shape:
        print("Both are equal...")
    else:
        print("Both are not equal...")
    
doubletranspose()