import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    
    # Prevent Division by Zero or log(0) issues by clipping predictions
    y_pred = np.clip(y_pred, 1e-15, 1.0 - 1e-15)
    
    # Number of samples
    n_samples = len(y_true)
    
    # Gather the predicted probability for the actual correct class
    correct_class_probs = y_pred[np.arange(n_samples), y_true]
    
    # Calculate mean negative log-likelihood
    loss = -np.mean(np.log(correct_class_probs))
    
    return float(loss)

    

    