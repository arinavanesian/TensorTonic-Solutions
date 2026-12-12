import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    p_arr =np.asarray(p)
    x_arr = np.asarray(x)
    avg= np.average(x_arr, weights = p_arr)
    return avg