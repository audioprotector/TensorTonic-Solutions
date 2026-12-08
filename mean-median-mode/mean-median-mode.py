from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = np.sort(np.array(x))
    n = len(np.array(x))
    mean = np.sum(np.array(x))/ len(np.array(x))
    if n % 2 != 0:
      #print("hi")
      d = int((n + 1)/2) 
      print(d)
      median = x[d-1]
      print(median)
    else:
      d = int(n) /2
      d = int(d)
      median = (x[d-1] + x[d]) /2  

    counts = {}
    for ele in x:
        if ele in counts:
            counts[ele] += 1
        else:
            counts[ele] = 1
            
    max_count = -1
    mode_val = None
    for key, value in counts.items():
        if value > max_count:
            max_count = value
            mode_val = key
    print(max_count)


    if max_count ==1:
      x = np.sort(x)

      mode_val = x[0]
            
    mode = float(mode_val)

      
    
    return {"mean": mean, "median": median, "mode": mode}