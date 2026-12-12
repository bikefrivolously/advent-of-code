import unittest
from pathlib import Path

from main import solve1, solve2

SAMPLE = Path(__file__).with_name("test_input.txt")
SAMPLE2 = Path(__file__).with_name("test_input.txt")


class TestPuzzle(unittest.TestCase):
    def setUp(self):
        self.lines = SAMPLE.read_text().splitlines()
        self.lines2 = SAMPLE2.read_text().splitlines()

    def test_part_1(self):
        self.assertEqual(solve1(self.lines), (10185, 13797))

    def test_part_2(self):
        self.assertEqual(solve2(self.lines2), -1)
