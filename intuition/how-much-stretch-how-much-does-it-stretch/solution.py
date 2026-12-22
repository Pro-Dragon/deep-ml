import math
def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
    # up = [matrix[0][1], matrix[1][1]]
    # across = [matrix[0][0], matrix[1][0]]
    # up_dist = math.dist(up, [0, 0])
    # across_dist = math.dist(across, [0, 0])
    # return (up_dist * across_dist) 
    return (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0]) 
