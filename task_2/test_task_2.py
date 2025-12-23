import math
import unittest

from task_2.task_2 import Segment, generate_segments


class PythagorasTreeTests(unittest.TestCase):
    def test_segment_count_matches_level(self):
        segments = generate_segments(level=3, length=100.0, origin=(0.0, 0.0))
        self.assertEqual(len(segments), 7)

    def test_first_segment_length(self):
        length = 80.0
        segments = generate_segments(level=1, length=length, origin=(0.0, 0.0))
        first = segments[0]
        dx = first.end[0] - first.start[0]
        dy = first.end[1] - first.start[1]
        computed = math.hypot(dx, dy)
        self.assertTrue(math.isclose(computed, length, rel_tol=1e-9))

    def test_segment_branches_from_tip(self):
        segments = generate_segments(level=2, length=10.0, origin=(0.0, 0.0))
        trunk = segments[0]
        left = segments[1]
        right = segments[2]
        self.assertEqual(trunk.end, left.start)
        self.assertEqual(trunk.end, right.start)


if __name__ == "__main__":
    unittest.main()
