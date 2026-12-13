"""A deterministic unit test with explicit boundary coverage."""
import unittest

def percentage(part: float, whole: float) -> float:
    if whole <= 0:
        raise ValueError("whole must be positive")
    if not 0 <= part <= whole:
        raise ValueError("part must be between zero and whole")
    return part / whole * 100

class PercentageTests(unittest.TestCase):
    def test_normal_value(self) -> None:
        self.assertEqual(percentage(1, 4), 25.0)

    def test_zero_part(self) -> None:
        self.assertEqual(percentage(0, 4), 0.0)

    def test_invalid_whole(self) -> None:
        with self.assertRaises(ValueError):
            percentage(1, 0)

if __name__ == "__main__":
    unittest.main()
