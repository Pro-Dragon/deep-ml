import math

def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    wrong = 0
    for i in range(0, len(forecast)) :
        wrong += (actual[i] - forecast[i]) * (actual[i] - forecast[i])
    return wrong / len(forecast)
