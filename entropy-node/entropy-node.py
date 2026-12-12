import numpy as np
def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    if len(y) == 0:
        return 0.0

    _, counts = np.unique(y, return_counts=True)
    print(f"Counrs per class: {counts}")
    
    prob = counts / len(y)
    print(f"Prob per class: {prob}")
    return float(np.average(-np.log2(prob), weights=prob))