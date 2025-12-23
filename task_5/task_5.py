from __future__ import annotations

from collections import deque
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from task_4.task_4 import Node


def bfs_order(root: Optional[Node]) -> List[Node]:
    if root is None:
        return []
    order: List[Node] = []
    queue: deque[Node] = deque([root])
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order


def dfs_order(root: Optional[Node]) -> List[Node]:
    if root is None:
        return []
    order: List[Node] = []
    stack: List[Node] = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def gradient(colors_count: int) -> List[str]:
    if colors_count <= 0:
        return []
    start = (16, 32, 64)
    end = (200, 220, 255)
    result = []
    for i in range(colors_count):
        ratio = i / max(1, colors_count - 1)
        r = int(start[0] + (end[0] - start[0]) * ratio)
        g = int(start[1] + (end[1] - start[1]) * ratio)
        b = int(start[2] + (end[2] - start[2]) * ratio)
        result.append(f"#{r:02X}{g:02X}{b:02X}")
    return result


def assign_colors(nodes: Sequence[Node]) -> Dict[str, str]:
    colors = gradient(len(nodes))
    return {node.id: color for node, color in zip(nodes, colors)}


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


def draw_with_colors(root: Node, color_map: Dict[str, str], output_path: Optional[Path] = None, show: bool = True) -> None:
    import matplotlib.pyplot as plt
    import networkx as nx

    tree = nx.DiGraph()
    positions = {root.id: (0, 0)}
    _add_edges(tree, root, positions)
    colors = [color_map.get(node_id, data["color"]) for node_id, data in tree.nodes(data=True)]
    labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}
    plt.figure(figsize=(8, 5))
    nx.draw(
        tree,
        pos=positions,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(output_path, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close()


def render_traversal_frames(
    root: Node,
    order: Sequence[Node],
    output_dir: Path,
    prefix: str,
    base_color: str,
    gradient_colors: Sequence[str],
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for step in range(1, len(order) + 1):
        visited = order[:step]
        color_map = {node.id: color for node, color in zip(visited, gradient_colors)}
        for node in order[step:]:
            color_map[node.id] = base_color
        frame_path = output_dir / f"{prefix}_{step:02d}.png"
        draw_with_colors(root, color_map, output_path=frame_path, show=False)


def demo(root: Node) -> None:
    bfs_nodes = bfs_order(root)
    dfs_nodes = dfs_order(root)
    print("BFS order:", [node.val for node in bfs_nodes])
    print("DFS order:", [node.val for node in dfs_nodes])
    bfs_colors = assign_colors(bfs_nodes)
    dfs_colors = assign_colors(dfs_nodes)
    print("Rendering BFS traversal colors...")
    draw_with_colors(root, bfs_colors)
    print("Rendering DFS traversal colors...")
    draw_with_colors(root, dfs_colors)
    output_dir = Path(__file__).parent / "output"
    print("Saving BFS traversal frames...")
    render_traversal_frames(root, bfs_nodes, output_dir, "bfs", base_color="#DADADA", gradient_colors=gradient(len(bfs_nodes)))
    print("Saving DFS traversal frames...")
    render_traversal_frames(root, dfs_nodes, output_dir, "dfs", base_color="#DADADA", gradient_colors=gradient(len(dfs_nodes)))


if __name__ == "__main__":
    root = Node(
        0,
        left=Node(4, left=Node(5), right=Node(10)),
        right=Node(1, left=Node(3)),
    )
    demo(root)
