def count_common_unique(list1, list2):
    # list1: list of strings
    # list2: list of strings
    # return an integer
    freq1 = {}
    freq2 = {}

    for word in list1:
        word = word.lower()
        freq1[word] = freq1.get(word, 0) + 1

    for word in list2:
        word = word.lower()
        freq2[word] = freq2.get(word, 0) + 1
    
    count = 0
    for i in freq1:
        if freq1[i] == 1 and freq2.get(i, 0) == 1:
            count += 1
    
    return count