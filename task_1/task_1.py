from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional, Tuple


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class LinkedList:
    def __init__(self, head: Optional[Node] = None) -> None:
        self.head = head

    @classmethod
    def from_iterable(cls, values: Iterable[int]) -> "LinkedList":
        head = tail = None
        for value in values:
            node = Node(value)
            if head is None:
                head = tail = node
            else:
                assert tail is not None
                tail.next = node
                tail = node
        return cls(head)

    def append(self, value: int) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    def to_list(self) -> list[int]:
        values = []
        current = self.head
        while current:
            values.append(current.value)
            current = current.next
        return values

    def reverse(self) -> None:
        self.head = reverse_list(self.head)

    def sort(self) -> None:
        self.head = merge_sort(self.head)

    @staticmethod
    def merge_sorted(first: "LinkedList", second: "LinkedList") -> "LinkedList":
        merged_head = merge_sorted_lists(first.head, second.head)
        return LinkedList(merged_head)


def reverse_list(head: Optional[Node]) -> Optional[Node]:
    previous = None
    current = head
    while current:
        nxt = current.next
        current.next = previous
        previous = current
        current = nxt
    return previous


def split_list(head: Node) -> Tuple[Optional[Node], Optional[Node]]:
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    middle = slow.next
    slow.next = None
    return head, middle


def merge_sorted_lists(first: Optional[Node], second: Optional[Node]) -> Optional[Node]:
    dummy = Node(0)
    tail = dummy
    left = first
    right = second
    while left and right:
        if left.value <= right.value:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next
    tail.next = left if left else right
    return dummy.next


def merge_sort(head: Optional[Node]) -> Optional[Node]:
    if head is None or head.next is None:
        return head
    left, right = split_list(head)
    sorted_left = merge_sort(left)
    sorted_right = merge_sort(right)
    return merge_sorted_lists(sorted_left, sorted_right)


if __name__ == "__main__":
    items = [5, 1, 3, 2, 4]
    lst = LinkedList.from_iterable(items)
    print("Original:", lst.to_list())
    lst.reverse()
    print("Reversed:", lst.to_list())
    lst.sort()
    print("Sorted:", lst.to_list())

    first = LinkedList.from_iterable([1, 3, 5])
    second = LinkedList.from_iterable([2, 4, 6, 7])
    merged = LinkedList.merge_sorted(first, second)
    print("Merged:", merged.to_list())
