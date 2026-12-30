import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    res=[]
    if mode=='row':
        for i in matrix:
            res.append(np.mean(i))  
    
    else:
        matrix = matrix.T
        for i in matrix:
            res.append(np.mean(i))
    return res