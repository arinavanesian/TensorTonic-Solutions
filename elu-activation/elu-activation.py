import math
import numpy as np
def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    # Write code here
    x_arr = np.asarray(x)
    return np.where(x_arr>0, x_arr, alpha*(np.exp(x_arr)-1))