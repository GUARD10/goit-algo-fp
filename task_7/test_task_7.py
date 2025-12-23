import random
import unittest

from task_7.task_7 import analytic_probabilities, format_table, simulate_rolls


class MonteCarloDiceTests(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        _, probabilities = simulate_rolls(500, rng=random.Random(0))
        total = sum(probabilities.values())
        self.assertAlmostEqual(total, 1.0, places=6)

    def test_counts_cover_all_sums(self):
        counts, _ = simulate_rolls(50, rng=random.Random(1))
        self.assertEqual(set(counts.keys()), set(range(2, 13)))
        self.assertEqual(sum(counts.values()), 50)

    def test_analytic_distribution(self):
        analytic = analytic_probabilities()
        self.assertAlmostEqual(sum(analytic.values()), 1.0)
        self.assertGreater(analytic[7], analytic[2])

    def test_format_table_contains_values(self):
        analytic = analytic_probabilities()
        table = format_table(analytic)
        self.assertIn("Sum | Probability", table)
        self.assertIn("  7 |", table)


if __name__ == "__main__":
    unittest.main()
