import math
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    temp = []
    for i in v :
        temp.append(0)
    unit_vector_L = [feature / math.dist(L, temp) for feature in L]
    #why unit vector means first let us see how we formed this unit vector of L if the entire vector is divided by the length of the vector from the origin then what we get if the length is 5 by dividing this we get the 1/5 part of the 5 (1/5 + 1/5 + 1/5 + 1/5 + 1/5) we get a single piece from the complete 5 length why we do this this can helpful when the direction vector (here L is direction vector) increases the length of the projection on the direction vector shouldn't be change the projection length is depends on the vector V so dividing it will get us the unit vector which has a length 1 so yes in simple words we are trying make a vector which has a length 1 how far the directional vector increases it doesn't matter because we converting it to the unit vector which has a length 1. now using this unit will help us to independent on the length of the directional vector now from at this point if we want the length of the projection then we'll use the unit vector and current vector V make dot product of them why and how dot product help for this by using the dot product it gives us the direct length of the projection try to remember the exact dot product formula which is
    #  V . L = |V|.|L| cosØ
    # this is the perfect dot product formula and from here if we try to send the |L| other side it will become
    # (V . L) / |L| = |V|.cosØ
    # here length = |V|.cosØ 
    # then we'll also look this equation as the (V . L) / |L| = length = |V|.cosØ
    # so here L / |L| -> unit_vector_L 
    # the vector which produce the projection V and the projection will fall on the vector L consider this as a line which has no end so the shadow will definetly fall on the line vector in this question look at the graph the dotted line helps us to realize that the shadow will fall because the light is perpendicular to it.
    # okay back to the length problem so we need to find the length of the projection then we simply multiply the unit_vector_L with the vector V. in this we'll get the length (how far V lands along L vector's line)
    # now at this point we need the actual projection point on the L vector's line which is the exact endpoint perpendicular projection on the L vector's line now we need that point where exactly the projection meets the L that the problem we're solving now
    # see the dot product formula with that we can get the length now we have the length from origin to the projection point think how can we get the projection point from this 
    # if we can use the unit_vector_L again to multiply with length then we can the projection point let us see how you know that the unit_vector_L length is 1 which is point on the same vector L now think that we need a point that has a known length here the length is known but the point is unknown we have initial point which is the unit_vector_L point if we try to increase length of the point then we can get the right point with the known length by just multiplying the unit vector with the length we can get the point later if we got the try to calcualte the length for that point from the origin it will be the length you known before finding this projection point.
    # try to think in this this will be more intuitive now we need to form a vector for the known length.
    # let us take an example if we have length 5 now we need to form the vector which should has a length 5 from the origin how and what we have
    # we unit_vector length = 1
    # now projected_vector length = 5 
    # length    vector
    #   1        unit_vector_L
    #   5        ?
    # we don't have the vector for the length 5 let us say if you got the projection point and tries to divide with it's length you end up with the unit vector when you have a point and you want continue on the line you add the same vector to reach to the next point on the vector line by adding the same vector results in length 2 and if you add one more then result in length 3 like that how many times you add the same vector to the resulting vector the distance is same if you start with the unit vector because it's distance is 1. that's the reason we multiply the distance with the vector to reach that point in the same line of the vector in that you'll get the projection point which is the vector projection.
    length = sum(i * j for i, j in zip(unit_vector_L, v)) 
    return [length * i for i in unit_vector_L]
