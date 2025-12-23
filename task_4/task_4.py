from __future__ import annotations

import uuid
from dataclasses import dataclass
from typing import List, Optional, Sequence


@dataclass
class Node:
    val: int
    color: str = "skyblue"
    left: Optional["Node"] = None
    right: Optional["Node"] = None
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            self.id = str(uuid.uuid4())


def build_heap_tree(values: Sequence[Optional[int]]) -> Optional[Node]:
    if not values:
        return None
    nodes: List[Optional[Node]] = [
        Node(val) if val is not None else None for val in values
    ]
    for index, node in enumerate(nodes):
        if node is None:
            continue
        left_index = 2 * index + 1
        right_index = 2 * index + 2
        if left_index < len(nodes):
            node.left = nodes[left_index]
        if right_index < len(nodes):
            node.right = nodes[right_index]
    return nodes[0]


def _add_edges(graph, node: Optional[Node], pos, x=0.0, y=0.0, layer=1) -> None:
    if node is None:
        return
    graph.add_node(node.id, color=node.color, label=node.val)
    if node.left:
        graph.add_edge(node.id, node.left.id)
        left_x = x - 1 / 2**layer
        pos[node.left.id] = (left_x, y - 1)
        _add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)
    if node.right:
        graph.add_edge(node.id, node.right.id)
        right_x = x + 1 / 2**layer
        pos[node.right.id] = (right_x, y - 1)
        _add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)


def draw_heap(root: Node) -> None:
    import matplotlib.pyplot as plt
    import networkx as nx

    tree = nx.DiGraph()
    positions = {root.id: (0, 0)}
    _add_edges(tree, root, positions)
    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}
    plt.figure(figsize=(8, 5))
    nx.draw(
        tree,
        pos=positions,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()


if __name__ == "__main__":
    sample_heap = [10, 4, 7, 1, 3, 6, 5]
    root = build_heap_tree(sample_heap)
    if root:
        print("Heap values:", sample_heap)
        draw_heap(root)
