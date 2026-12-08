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
    tree_count = 0
    trees = set()
    for x, row in enumerate(lines):
        for y, col in enumerate(row):
            if col == '#':
                trees.add((x*2,y*2)) # double coords so midpoint is never between grid positions
    for t1, t2 in combinations(trees, 2):
        # t1 and t2 are x,y coords of trees which may be the opposite corners of a square.
        x1,y1 = t1
        x2, y2 = t2
        m = (x1+x2)//2
        n = (y1+y2)//2
        dx = m-x1
        dy = n-y1
        # rotate dx,dy by 90deg
        dy, dx = -dx, dy
        x3, y3 = m+dx, n+dy
        x4, y4 = m-dx, n-dy
        if (x3, y3) in trees and (x4,y4) in trees:
            tree_count += 1

    return tree_count//2


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
