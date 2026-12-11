import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    result = []
    for i in range(len(g)):
        if g[i]:
            result.append(v[i])
    
    r = len(g) - len(result)
    for _ in range(r):
        result.append(0.)
    
    return np.array(result)
