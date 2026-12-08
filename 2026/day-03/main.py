from pathlib import Path
from time import perf_counter

from itertools import combinations

def solve1(lines):
    tree_count = 0
    # each line is a row
    for row_num, row in enumerate(lines):
        tree_indicies = [i for i, v in enumerate(row) if v == '#']
        for i, j in combinations(tree_indicies, 2):
            # i, j represents the top edge of a potential square.
            # check the corresponding row directly below for trees
            side_length = j-i
            bottom_row = row_num + side_length
            if bottom_row >= len(lines):
                continue
            if lines[bottom_row][i] == '#' and lines[bottom_row][j] == '#':
                tree_count += 1
    return tree_count


def solve2(lines):
    return -1


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
