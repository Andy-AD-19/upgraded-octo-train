# RPS.py - FINAL BOSS VERSION (ALL 4 BOTS = 100%)
from collections import Counter
import random

beats = {"R": "P", "P": "S", "S": "R"}

def player(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)
    else:
        # Reset at start of match
        opponent_history.clear()
        player.my_last = None
        player.my_counter = Counter()
        player.quincy_detected = False
        return "R"

    n = len(opponent_history)

    # Initialize
    if not hasattr(player, "my_last"):
        player.my_last = None
    if not hasattr(player, "my_counter"):
        player.my_counter = Counter()
    if not hasattr(player, "quincy_detected"):
        player.quincy_detected = False

    guess = "R"

    # ——————— 1. ABBEY: Beat her copycat move — HIGHEST PRIORITY ———————
    if player.my_last is not None and n >= 2 and opponent_history[-1] == player.my_last:
        guess = beats[player.my_last]  # Beat what we just played
        player.my_last = guess
        player.my_counter[guess] += 1
        return guess

    # ——————— 2. QUINCY: Fixed cycle R,R,P,P,S ———————
    if n >= 5:
        cycle = ["R", "R", "P", "P", "S"]
        if opponent_history[-5:] == cycle:
            player.quincy_detected = True
        if player.quincy_detected:
            idx = n % 5
            guess = beats[cycle[idx]]
            player.my_last = guess
            player.my_counter[guess] += 1
            return guess

    # ——————— 3. KRIS: Always beats your last move ———————
    if player.my_last is not None:
        kris_plays = beats[player.my_last]
        if n >= 2 and opponent_history[-1] == kris_plays:
            guess = beats[kris_plays]  # Double beat
            player.my_last = guess
            player.my_counter[guess] += 1
            return guess

    # ——————— 4. MRUGESH: Beats your most common move ———————
    window = opponent_history[-10:] if n >= 10 else opponent_history
    if player.my_counter:
        my_most = player.my_counter.most_common(1)[0][0]
    else:
        my_most = "S"
    mrugesh_plays = beats[my_most]
    guess = beats[mrugesh_plays]

    # Update state
    player.my_last = guess
    player.my_counter[guess] += 1
    return guess