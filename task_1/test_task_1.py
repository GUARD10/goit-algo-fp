import unittest

from task_1.task_1 import LinkedList, Node, merge_sort, merge_sorted_lists, reverse_list


class LinkedListTests(unittest.TestCase):
    def test_reverse_list(self):
        head = LinkedList.from_iterable([1, 2, 3]).head
        reversed_head = reverse_list(head)
        self.assertEqual(LinkedList(reversed_head).to_list(), [3, 2, 1])

    def test_merge_sort(self):
        head = LinkedList.from_iterable([4, 1, 3, 2]).head
        sorted_head = merge_sort(head)
        self.assertEqual(LinkedList(sorted_head).to_list(), [1, 2, 3, 4])

    def test_merge_sorted_lists_handles_different_lengths(self):
        first = LinkedList.from_iterable([1, 3, 5]).head
        second = LinkedList.from_iterable([2, 4, 6, 7]).head
        merged = merge_sorted_lists(first, second)
        self.assertEqual(
            LinkedList(merged).to_list(),
            [1, 2, 3, 4, 5, 6, 7],
        )

    def test_linked_list_append_and_to_list(self):
        lst = LinkedList()
        for i in [2, 1, 3]:
            lst.append(i)
        self.assertEqual(lst.to_list(), [2, 1, 3])

    def test_node_structure(self):
        head = Node(1, Node(2))
        left, right = head, head.next
        self.assertEqual(left.value, 1)
        self.assertEqual(right.value, 2)


if __name__ == "__main__":
    unittest.main()
