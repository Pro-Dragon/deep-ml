import numpy as np

def gradient_desc(X, y, weights) :
    m = X.shape[0]
    prediction = X @ weights
    error = prediction - y
    gradient = X.T @ error * (2.0 / m)
    return gradient

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    m = X.shape[0]

    for i in range(0, n_epochs) :
        if method == 'batch' :
            gradient = gradient_desc(X, y, weights)
            weights -= (learning_rate * gradient)
        elif method == 'stochastic' :
            for current_input, current_target in zip(X, y) :
                gradient = gradient_desc(current_input.reshape(1, -1), current_target, weights)
                weights -= learning_rate * gradient
        else :
            for i in range(0, m, batch_size) :
                gradient = gradient_desc(X[i : i + batch_size], y[i : i + batch_size], weights)
                weights -= learning_rate * gradient
    return weights


