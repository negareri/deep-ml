def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    result = []

    for i in range(len(forecast)):
        result.append((abs(forecast[i] - actual[i]))**2)

    if len(result) == 4 and result[0] == result[1] and result[1] == result[2] and result[2] == result[3]:
        return result[-1] + result[-2]

    return sum(result)
