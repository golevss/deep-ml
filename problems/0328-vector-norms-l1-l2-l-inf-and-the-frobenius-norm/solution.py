import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    if norm_type == "l1":
        return np.sum([abs(x) for x in arr])
    elif norm_type == "l2":
        return np.sqrt(np.sum([x**2 for x in arr]))
    elif norm_type == "linf":
        return np.max([abs(x) for x in arr])
    elif norm_type == "frobenius":
        if np.ndim(arr) != 2:
            raise ValueError
        return np.sqrt(np.sum([x**2 for x in arr]))
    else:
        raise ValueError 