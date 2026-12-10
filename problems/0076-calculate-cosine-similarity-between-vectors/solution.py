import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    sq_v1 = [i**2 for i in v1] #np.linalg.norm(v1)
    sq_v2 = [i**2 for i in v2] #np.linalg.norm(v2)
    dist_v1 = np.sqrt(np.sum(sq_v1))
    dist_v2 = np.sqrt(np.sum(sq_v2))

    prod= np.dot(v1,v2)
    res = prod/(dist_v1*dist_v2)

    return res