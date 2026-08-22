import numpy as np

def generate_signal(N):
    t = np.arange(N)
    
    # Try different signals
    signal = np.sin(2 * np.pi * t / N)   # sine wave
    
    return signal
