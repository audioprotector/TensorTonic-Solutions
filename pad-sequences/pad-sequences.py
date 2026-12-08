import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    if max_len is None:
      max_len = max(len(seq) for seq in seqs) if seqs else 0
    
    arr = np.full((len(seqs),max_len),fill_value =pad_value )

    #print(arr)

    if max_len is None:
      return arr

    for i in range(len(seqs)):
      #print(i,seqs[i], len(seqs[i]))
      if max_len > len(seqs[i]):
        d= len(seqs[i])
      else:
        d = max_len
      for j in range(d):
        #print('j',j, 'i', i)
        arr[i,j] = seqs[i][j]
        #print(arr)
    
    return arr
    
            

    

            

    

    