import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    
    x = np.array(x)
    x_mean = np.mean(x)
    variance = np.sum(np.square(x  - x_mean)) / (len(x) - 1)
    std = np.sqrt(variance)
    return { "variance": variance, "standard_deviation": std}
    