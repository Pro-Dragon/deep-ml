import math

def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    dot_product = sum([i * j for i, j in zip(arrow, direction)])
    magnitude = math.sqrt(direction[0] ** 2 + direction[1] ** 2)
    return dot_product / magnitude
