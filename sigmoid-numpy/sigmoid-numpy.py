import numpy as np


def sigmoid(x: list | float) -> np.ndarray | float:
    x_arr = np.asarray(x, dtype=float)
    result = 1 / (1 + np.exp(-x_arr))
    return float(result) if np.isscalar(x) else result