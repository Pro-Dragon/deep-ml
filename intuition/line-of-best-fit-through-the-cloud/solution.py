import math

def cost_func(actual, predicted) :
    n = len(actual)
    loss = 0
    for i in range(0, n) :
        loss += math.pow(actual[i] - predicted[i], 2)
    
    return loss / n

def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    n = len(xs)
    predicted = []
    slopes = []
    for i in range(0, n) :
        slopes.append(ys[i] / xs[i])
    
    # mini = min(slopes)
    # maxi = max(slopes)
    # mini_slope = maxi
    # loss = -1
    # for current_slope in range(mini, maxi + 1) :
    #     predicted = [x * current_slope for x in xs]
    #     res = cost_func(ys, predicted)
    #     if current_slope == mini or loss > res:
    #         loss = res
    #         mini_slope = current_slope
    
    return sum([x * y for x, y in zip(xs, ys)]) / sum(x ** 2 for x in xs)
            
        
