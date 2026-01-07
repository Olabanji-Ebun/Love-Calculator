import unittest
from main import calculate_love_score

class TestLoveCalculator(unittest.TestCase):

    def test_calculate_love_score_standard(self):
        # "True", "Love"
        # T=1, R=1, U=1, E=1 (True) + E=1 (Love) = 2. Total E=2.
        # First digit: T(1) + R(1) + U(1) + E(2) = 5
        # Second digit: L(1) + O(1) + V(1) + E(2) = 5
        # Score 55
        score, message = calculate_love_score("True", "Love")
        self.assertEqual(score, 55)
        self.assertIn("Your score is 55.", message)

    def test_calculate_love_score_alright(self):
        # "Kanye West", "Kim Kardashian" -> Score 42
        score, message = calculate_love_score("Kanye West", "Kim Kardashian")
        self.assertEqual(score, 42)
        self.assertIn("you are alright together", message)

    def test_calculate_love_score_coke_mentos(self):
        # Need a score < 10 or > 90
        # "T", "T" -> T=2, R=0, U=0, E=0 -> First=2
        # L=0, O=0, V=0, E=0 -> Second=0
        # Score 20 (Wait, 2 and 0 is 20, which is normal)

        # Try empty names? No, names are usually checked for empty in main.
        # Let's try to get > 90.
        # Need lots of TRUE and LOVE.
        # "Truer", "Lover"
        # T=1, R=3, U=1, E=2 -> 7
        # L=1, O=1, V=1, E=2 -> 5
        # 75. Not enough.

        # "Ttttrrrruuuueeee", "Lllloooovvvveeee"
        # T=4, R=4, U=4, E=8 -> 20.
        # L=4, O=4, V=4, E=8 -> 20.
        # Score 2020.
        # int("20" + "20") -> 2020.
        # 2020 > 90.
        score, message = calculate_love_score("Ttttrrrruuuueeee", "Lllloooovvvveeee")
        self.assertEqual(score, 2020)
        self.assertIn("coke and mentos", message)

        # Try < 10
        # "A", "B" -> 0, 0 -> 0.
        score, message = calculate_love_score("A", "B")
        self.assertEqual(score, 0)
        self.assertIn("coke and mentos", message)

    def test_case_insensitivity(self):
        score1, _ = calculate_love_score("alice", "bob")
        score2, _ = calculate_love_score("ALICE", "BOB")
        self.assertEqual(score1, score2)

if __name__ == "__main__":
    unittest.main()
