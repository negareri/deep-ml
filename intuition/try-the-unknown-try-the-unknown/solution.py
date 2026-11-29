import numpy as np

def pick_machine(average_wins, plays, total_plays):
    # average_wins: each machine's average payout so far (0 if never played)
    # plays: how many times each machine has been played
    # total_plays: all plays so far
    # return the position of the machine to play next (0 = the first)
    average_wins = np.array(average_wins)
    plays = np.array(plays)

    ucp = []
    for i in range(len(plays)):
        ucp.append(average_wins[i] + np.sqrt(2 * np.log(total_plays) / plays[i]))
    
    return np.argmax(ucp)