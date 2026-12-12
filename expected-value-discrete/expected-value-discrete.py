import numpy as np


def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    p_arr = np.asarray(p, dtype=np.float64)
    return float(np.dot(x_arr, p_arr))
