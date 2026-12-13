def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    summ=0
    denom=0
    for i in range(len(xs)):
        summ+=(xs[i]*ys[i])
        denom+=(xs[i]*xs[i])
    

    res = summ/denom
    return res
    

