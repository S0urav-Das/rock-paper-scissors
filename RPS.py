def player(prev_play, opponent_history=[], my_history=[], play_order={}):
    if prev_play == "":
        opponent_history.clear()
        my_history.clear()
        play_order.clear()
        first_move = "R"
        my_history.append(first_move)
        return first_move

    opponent_history.append(prev_play)
    beat = {"R": "P", "P": "S", "S": "R"}

    n = 5
    if len(opponent_history) >= n:
        seq = "".join(opponent_history[-n:])
        play_order[seq] = play_order.get(seq, 0) + 1

    if len(opponent_history) >= n - 1:
        context = "".join(opponent_history[-(n - 1) :])
        candidates = {
            move: play_order.get(context + move, 0) for move in ["R", "P", "S"]
        }
        best_next = max(candidates, key=candidates.get)
        if candidates[best_next] > 0:
            guess = beat[best_next]
        else:
            guess = beat[prev_play]
    else:
        guess = beat[prev_play]

    my_history.append(guess)
    return guess
  
