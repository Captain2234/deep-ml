import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    rows = len(a)
    cols = len(a[0])
    if rows*cols!=new_shape[0]*new_shape[1]:
        return []
    arr=[]
    for row in a:
        for num in row:
            arr.append(num)

    idx = 0
    reshaped_matrix = []
    for i in range(new_shape[0]):
        temp = []
        for j in range(new_shape[1]):
            temp.append(arr[idx])
            idx += 1
        reshaped_matrix.append(temp)
    return reshaped_matrix