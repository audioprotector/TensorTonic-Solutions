import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A= np.array(A)
    M,N = A.shape
    arr = np.full((N,M), fill_value=0)
    #print(arr)
    for i in range(len(A)):
        for j in range(len(A[i])):
          #print(i,j)
          #print(A[i][j])
          arr[j][i] = A[i][j]
    return arr
