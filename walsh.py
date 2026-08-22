import numpy as np
from scipy.linalg import hadamard

def walsh_transform(x):
    N = len(x)
    
    H = hadamard(N)
    
    # Normalize → Walsh transform
    W = H / np.sqrt(N)
    
    y = np.dot(W, x)
    
    return y
