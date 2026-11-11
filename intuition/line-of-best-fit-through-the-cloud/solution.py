def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    a = 0
    b = 0
    
    for x, y in zip(xs, ys):
        a += x * y
        b += x * x 

    return a/b
