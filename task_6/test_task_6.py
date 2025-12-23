import unittest

from task_6.task_6 import dynamic_programming, greedy_algorithm, items


class FoodSelectionTests(unittest.TestCase):
    def test_greedy_respects_budget(self):
        budget = 80
        result = greedy_algorithm(items, budget)
        total_cost = sum(items[name]["cost"] for name in result)
        self.assertLessEqual(total_cost, budget)
        self.assertEqual(set(result), {"cola", "potato", "hot-dog", "pepsi"})

    def test_dynamic_programming_optimal_choice(self):
        budget = 50
        result = dynamic_programming(items, budget)
        total_calories = sum(items[name]["calories"] for name in result)
        self.assertEqual(total_calories, 670)
        self.assertLessEqual(sum(items[name]["cost"] for name in result), budget)

    def test_empty_budget(self):
        self.assertEqual(greedy_algorithm(items, 0), [])
        self.assertEqual(dynamic_programming(items, 0), [])


if __name__ == "__main__":
    unittest.main()
