import unittest
from unittest.mock import patch

from main import main, outcome


class GameTests(unittest.TestCase):
    def test_all_matchups(self):
        moves = ["rock", "paper", "scissors"]
        win, loss, draw = "You win!", "Computer wins!", "Draw!"
        expected = [[draw, loss, win], [win, draw, loss], [loss, win, draw]]
        for i, player in enumerate(moves):
            for j, computer in enumerate(moves):
                with self.subTest(player=player, computer=computer):
                    self.assertEqual(outcome(player, computer), expected[i][j])

    def test_retry_and_print_only_one_result(self):
        with patch("builtins.input", side_effect=["?", " R "]), \
             patch("random.choice", return_value="rock"), \
             patch("builtins.print") as output:
            main()
        self.assertEqual([call.args[0] for call in output.call_args_list], [
            "Please enter r, p, or s.",
            "You chose rock. Computer chose rock.",
            "Draw!",
        ])
