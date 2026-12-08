import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    result = 0
    A_mag = 0
    B_mag = 0
    # Write code here
    for ele in zip(a,b):
        result += ele[0] * ele[1]
        A_mag += ele[0] * ele[0]
        B_mag += ele[1] * ele[1]
    A_mag = np.sqrt(A_mag)
    B_mag = np.sqrt(B_mag)
    if A_mag == 0 or B_mag==0 :
      result =0
    else:
      result = result / (A_mag * B_mag)
    
    result = float(result)

    return result
        
    #print(result, type(result))