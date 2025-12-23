import unittest
from pathlib import Path

from task_3.task_3 import (
    Graph,
    build_demo_graph,
    describe_graph,
    dijkstra,
    render_graph_png,
)


class DijkstraTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph()
        self.graph.add_edge("A", "B", 1, bidirectional=True)
        self.graph.add_edge("A", "C", 4, bidirectional=True)
        self.graph.add_edge("B", "C", 2, bidirectional=True)
        self.graph.add_edge("B", "D", 5, bidirectional=True)
        self.graph.add_edge("C", "D", 1, bidirectional=True)

    def test_distances_from_start(self):
        distances = dijkstra(self.graph, "A")
        expected = {"A": 0.0, "B": 1.0, "C": 3.0, "D": 4.0}
        self.assertEqual(distances, expected)

    def test_single_node_graph(self):
        single = Graph()
        single.add_edge("X", "X", 0)
        distances = dijkstra(single, "X")
        self.assertEqual(distances, {"X": 0.0})

    def test_build_demo_graph_nodes(self):
        graph = build_demo_graph()
        self.assertIn("Вокзал", graph.adj)
        self.assertIn("Музей", graph.adj)
        self.assertIn("Парк", graph.adj)

    def test_describe_graph_contains_edges(self):
        graph = build_demo_graph()
        description = describe_graph(graph)
        self.assertIn("Вокзал -- 4 -- Музей", description)
        self.assertIn("Парк -- 3 -- Університет", description)

    def test_render_graph_png_creates_file(self):
        graph = build_demo_graph()
        path = Path("task_3") / "source" / "test_graph.png"
        if path.exists():
            path.unlink()
        result = render_graph_png(graph, path)
        try:
            self.assertTrue(result.exists())
            self.assertGreater(result.stat().st_size, 0)
        finally:
            if path.exists():
                path.unlink()


if __name__ == "__main__":
    unittest.main()
