import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    # return reshaped_matrix
    arr=np.array(a)
    return [] if arr.size!=new_shape[0]*new_shape[1] else arr.reshape(new_shape).tolist()


