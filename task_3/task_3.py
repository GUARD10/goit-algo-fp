from __future__ import annotations

import heapq
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

from utils.visuals import render_graph_png as render_graph_png_util


class Graph:
    def __init__(self) -> None:
        self.adj: Dict[str, Dict[str, float]] = {}

    def add_edge(self, source: str, target: str, weight: float, bidirectional: bool = False) -> None:
        self.adj.setdefault(source, {})[target] = weight
        if bidirectional:
            self.adj.setdefault(target, {})[source] = weight

    def neighbors(self, node: str) -> Iterable[Tuple[str, float]]:
        return self.adj.get(node, {}).items()


def dijkstra(graph: Graph, start: str) -> Dict[str, float]:
    distances: Dict[str, float] = {start: 0.0}
    visited: set[str] = set()
    heap: List[Tuple[float, str]] = [(0.0, start)]

    while heap:
        current_distance, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        for neighbor, weight in graph.neighbors(node):
            distance = current_distance + weight
            if neighbor not in distances or distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))
    return distances


def describe_graph(graph: Graph) -> str:
    edges = []
    seen: set[tuple[str, str]] = set()
    for source, targets in graph.adj.items():
        for target, weight in targets.items():
            key = tuple(sorted((source, target)))
            if key in seen:
                continue
            seen.add(key)
            edges.append((source, target, weight))
    edges.sort(key=lambda item: (item[0], item[1]))
    lines = ["Graph edges:"]
    for source, target, weight in edges:
        lines.append(f"{source} -- {weight} -- {target}")
    return "\n".join(lines)


def build_demo_graph() -> Graph:
    graph = Graph()
    edges = [
        ("Вокзал", "Музей", 4),
        ("Вокзал", "Парк", 2),
        ("Музей", "Парк", 5),
        ("Музей", "Театр", 10),
        ("Парк", "Університет", 3),
        ("Університет", "Театр", 4),
        ("Театр", "Ринок", 11),
    ]
    for source, target, weight in edges:
        graph.add_edge(source, target, weight, bidirectional=True)
    return graph


def render_graph_png(graph: Graph, path: Path) -> Path:
    return render_graph_png_util(graph.adj, path, title="Transport network (demo)")


if __name__ == "__main__":
    graph = build_demo_graph()
    output_path = Path(__file__).parent / "source" / "graph.png"
    render_graph_png(graph, output_path)
    start = "Вокзал"
    distances = dijkstra(graph, start)
    print(f"Shortest distances from {start}:")
    for node, distance in sorted(distances.items()):
        print(f"  {node}: {distance}")
    print(f"Graph image saved to {output_path.resolve()}")
