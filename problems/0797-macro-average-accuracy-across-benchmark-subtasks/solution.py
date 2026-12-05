def macro_average_accuracy(subtask_results: dict) -> float:
    """
    Compute the unweighted macro-average accuracy across benchmark subtasks.
    Each value in subtask_results is a list of (prediction, label) tuples.
    Return the macro-average accuracy rounded to 4 decimals.
    """
    ak = []
    for k in subtask_results.keys():

        if len(subtask_results[k]) == 0:
            ak.append(0.0)
        
        else:
            trues = 0
            for i in subtask_results[k]:
                if i[0] == i[1]:
                    trues += 1
            ak.append(trues/len(subtask_results[k]))

    if len(ak) == 0:
        return 0.0
    
    amacro = sum(ak)/len(ak)

    return amacro