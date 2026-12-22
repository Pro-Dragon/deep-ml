import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b) :
        return -1
    b = list(zip(*b))
    c = [
            [sum(A * B for A, B in zip(a_row, b_col)) for a_row in b]
            for b_col in a
    ]
    # print(c)
    return c