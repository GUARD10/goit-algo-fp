import unittest

from task_4.task_4 import Node
from task_5.task_5 import assign_colors, bfs_order, dfs_order, gradient


class TraversalTests(unittest.TestCase):
    def setUp(self):
        self.root = Node(
            0,
            left=Node(4, left=Node(5), right=Node(10)),
            right=Node(1, left=Node(3)),
        )

    def test_bfs_order(self):
        order = bfs_order(self.root)
        self.assertEqual([node.val for node in order], [0, 4, 1, 5, 10, 3])

    def test_dfs_order(self):
        order = dfs_order(self.root)
        self.assertEqual([node.val for node in order], [0, 4, 5, 10, 1, 3])

    def test_gradient_progression(self):
        colors = gradient(3)
        self.assertEqual(len(colors), 3)
        self.assertTrue(colors[0].startswith("#"))
        self.assertNotEqual(colors[0], colors[-1])

    def test_assign_colors_matches_nodes(self):
        order = bfs_order(self.root)
        color_map = assign_colors(order)
        self.assertEqual(len(color_map), len(order))
        for node in order:
            self.assertIn(node.id, color_map)


if __name__ == "__main__":
    unittest.main()
