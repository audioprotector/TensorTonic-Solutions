import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = []
    for ele in x:
        if ele != 1:
            pmf.append((1-p))
        else:
            pmf.append(p)

    mean = p
    variance = p * (1-p)
    return {"pmf":pmf, "mean": mean, "variance": variance}
    

    
            