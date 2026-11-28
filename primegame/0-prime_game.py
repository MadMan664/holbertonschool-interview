#!/usr/bin/python3
"""Prime game."""


def isWinner(x, nums):
    """Return the name of the player who won the most rounds."""
    rounds = nums[:x]
    top = max(rounds, default=0)
    sieve = [True] * (top + 1)
    count = [0] * (top + 1)
    for i in range(2, top + 1):
        if sieve[i]:
            for j in range(i * i, top + 1, i):
                sieve[j] = False
        count[i] = count[i - 1] + sieve[i]
    maria = sum(1 for n in rounds if count[n] % 2)
    ben = len(rounds) - maria
    if maria == ben:
        return None
    return "Maria" if maria > ben else "Ben"
