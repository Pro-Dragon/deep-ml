import numpy as np
import math
def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a numpy array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    # Your code here
    numerical_gradient = []
    for i in range(0, x.shape[0]) :
        temp1 = x.copy()
        temp2 = x.copy()
        temp1[i] += epsilon
        temp2[i] -= epsilon
        numerical_gradient.append((f(temp1) - f(temp2)) / (2.0 * epsilon))
    numerator = np.linalg.norm(numerical_gradient - analytical_grad)
    denominator = (np.linalg.norm(numerical_gradient) + np.linalg.norm(analytical_grad))
    if denominator == 0 :
        relative_error = 0
    else :
        relative_error =  numerator / denominator 
    return (numerical_gradient, relative_error)