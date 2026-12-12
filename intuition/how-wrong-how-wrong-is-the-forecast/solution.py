def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    lst = []
    for i in range(len(forecast)):
        lst.append(abs(forecast[i]-actual[i]))

    val=0
    for i in lst:
        val=val+i**2
    
    val= val/len(forecast)
    return val
