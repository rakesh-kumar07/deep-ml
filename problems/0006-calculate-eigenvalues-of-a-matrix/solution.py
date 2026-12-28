import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    # return eigenvalues
    a=np.array(matrix)
    eigenvalues,eigenvector = np.linalg.eig(a)
    return np.real_if_close(eigenvalues).tolist()