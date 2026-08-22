import numpy as np
from scipy.linalg import hadamard

def hadamard_transform(x):
    N = len(x)
    
    H = hadamard(N)   # Hadamard matrix
    
    y = np.dot(H, x)
    
    return y
