from pathlib import Path
from time import perf_counter


def solve1(lines):
    tree_count = 0
    # each line is a row
    for row_num, row in enumerate(lines):
        i, j = 0, 0
        while i < len(row):
            if row[i] == '#':
                j = i+1
                while j < len(row):
                    if row[j] == '#':
                        side_length = j-i
                        bottom_row = row_num + side_length
                        if bottom_row < len(lines):
                            if lines[bottom_row][i] == '#' and lines[bottom_row][j] == '#':
                                tree_count += 1
                    j += 1
            i += 1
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
