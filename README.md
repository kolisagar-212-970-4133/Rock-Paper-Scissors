# Rock, paper, scissors

Play a single round against the computer in your terminal. The game uses Python's standard library and accepts **r** for rock, **p** for paper or **s** for scissors.

## Play

```sh
git clone https://github.com/kolisagar-212-970-4133/Rock-Paper-Scissors.git
cd Rock-Paper-Scissors
python3 main.py
```

Use Python 3.8+ or the Windows `py` launcher. Uppercase letters and surrounding spaces are accepted. Invalid entries prompt you to try again.

## How a round works

[main.py](main.py) handles input and chooses a random move. The separate `outcome(player, computer)` function resolves a round without reading input or generating random numbers.

| Your move | Computer plays rock | Paper | Scissors |
| --- | --- | --- | --- |
| Rock | Draw | Lose | Win |
| Paper | Win | Draw | Lose |
| Scissors | Lose | Win | Draw |

## Verify the rules

Run `python3 -m unittest -v`. The [test suite](test_main.py) checks all nine combinations and simulates an invalid entry followed by a draw. The regression test verifies that the game prints exactly one result.
