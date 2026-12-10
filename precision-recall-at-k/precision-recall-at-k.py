import numpy as np
def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    top_k = np.unique(np.asarray(recommended[:k]))
    rel_arr= np.unique(np.asarray(relevant))
    if top_k.size ==0 or rel_arr.size ==0:
        return [0.0, 0.0]
    hits = np.isin(top_k, rel_arr).sum()
    precision = float(hits)/float(k)
    recall= float(hits)/ float(rel_arr.size)
    print(f"Hits: {hits}")

    return [precision, recall]
    