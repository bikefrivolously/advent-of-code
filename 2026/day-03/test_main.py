import unittest
from pathlib import Path

from main import solve1, solve2

SAMPLE = Path(__file__).with_name("test_input.txt")
SAMPLE2 = Path(__file__).with_name("test_input2.txt")

def get_puzzles(p: Path):
    delim = "===" 
    lines = p.read_text().splitlines()
    puzzle_lines = []
    i = 0
    found_start = False
    for j, line in enumerate(lines, start=1):
        if line == delim:
            if not found_start:
                found_start = True
                puzzle_lines.append([])
                continue
            found_start = False
            i += 1
            continue
        puzzle_lines[i].append(line)
    return puzzle_lines


class TestPuzzle(unittest.TestCase):
    def setUp(self):
        self.puzzle_lines = get_puzzles(SAMPLE)
        self.p2_puzzle_lines = get_puzzles(SAMPLE2)


    def test_part_1(self):
        answers = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]
        for lines, answer in zip(self.puzzle_lines, answers):
            self.assertEqual(solve1(lines), answer)

    def test_part_2(self):
        answers = [1, 1, 1, 1, 6, 6, 5, 196]
        for lines, answer in zip(self.p2_puzzle_lines, answers):
            self.assertEqual(solve2(lines), answer)
