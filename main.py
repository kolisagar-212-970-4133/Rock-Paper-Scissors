"""Play one round of rock, paper, scissors in the terminal."""

import random

MOVES = {"r": "rock", "p": "paper", "s": "scissors"}
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def outcome(player, computer):
    """Return the result for two move names."""
    if player not in BEATS or computer not in BEATS:
        raise ValueError("Unknown move")
    if player == computer:
        return "Draw!"
    if BEATS[player] == computer:
        return "You win!"
    return "Computer wins!"


def main():
    while True:
        choice = input("Rock (r), paper (p), or scissors (s)? ").strip().lower()
        if choice in MOVES:
            break
        print("Please enter r, p, or s.")

    player = MOVES[choice]
    computer = random.choice(list(MOVES.values()))
    print(f"You chose {player}. Computer chose {computer}.")
    print(outcome(player, computer))


if __name__ == "__main__":
    main()
