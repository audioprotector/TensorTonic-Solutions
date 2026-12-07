
def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    n_samples, n_features = X.shape
    w = np.zeros(n_features)
    b =0

    for i in range(steps):

    
        logits = np.add(np.dot(X,w), b)
        probability = _sigmoid(logits)
        prediction = np.asarray(probability >=0.5)
        error = probability - y
        loss_w = np.dot(X.T,error) / len(y)
        loss_b = np.sum(error) / len(y)

        w = w - lr * loss_w
        b = b - lr * loss_b
         
    
    return w,b 