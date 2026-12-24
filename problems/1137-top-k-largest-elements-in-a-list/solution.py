def top_three_largest(values):
    # values: list of numbers
    # return the three largest values in descending order
    
    sorted_v = sorted(values, reverse=True)

    return sorted_v[:3]