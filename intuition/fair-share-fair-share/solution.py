def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    s = 0

    for i in values:
        s += i
    
    return s/len(values)

