import unittest
from pathlib import Path

from main import solve1, solve2, solve1_barcode


SAMPLE = Path(__file__).with_name("test_input.txt")
SAMPLE2 = Path(__file__).with_name("test_input2.txt")


class TestPuzzle(unittest.TestCase):
    def setUp(self):
        self.lines = SAMPLE.read_text().splitlines()
        self.lines2 = SAMPLE2.read_text().splitlines()

    def test_part_1(self):
        answers = [3, 2, 5, 4, 1, 1]
        for barcode, answer in zip(self.lines, answers, strict=True):
            self.assertEqual(solve1_barcode(barcode), answer)

    def test_part_2(self):
        self.assertEqual(solve1_barcode("".join(self.lines2)), 16)
