import numpy as np


def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x =np.asarray(x)
    nom = np.exp(x)-np.exp(-x)
    denom =np.exp(x)+np.exp(-x)
    return nom/denom