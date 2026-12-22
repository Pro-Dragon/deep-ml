import numpy as np
import math
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if len(a[0]) != len(b) :
        return -1
    res = []
    for vec in a :
        sum = 0
        for c, d in zip(vec, b) :
            sum += (c * d)
        res.append(sum)

    return res