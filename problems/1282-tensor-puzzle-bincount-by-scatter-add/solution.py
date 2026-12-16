import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    result = []

    for i in range(n_bins):
        result.append(np.sum(a == i))
    
    return np.array(result)
