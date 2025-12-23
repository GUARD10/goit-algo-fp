import unittest

from task_4.task_4 import Node, build_heap_tree


class HeapVisualizationTests(unittest.TestCase):
    def test_build_heap_tree_structure(self):
        values = [10, 4, 7, 1, 3, 6, 5]
        root = build_heap_tree(values)
        self.assertIsNotNone(root)
        assert root  # type checker hint
        self.assertEqual(root.val, 10)
        self.assertEqual(root.left.val, 4)
        self.assertEqual(root.right.val, 7)
        self.assertEqual(root.left.left.val, 1)
        self.assertEqual(root.left.right.val, 3)
        self.assertEqual(root.right.left.val, 6)
        self.assertEqual(root.right.right.val, 5)

    def test_handles_none_entries(self):
        values = [9, None, 8]
        root = build_heap_tree(values)
        self.assertIsNotNone(root)
        assert root
        self.assertIsNone(root.left)
        self.assertEqual(root.right.val, 8)


if __name__ == "__main__":
    unittest.main()
