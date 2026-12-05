from pathlib import Path
from time import perf_counter


def count_and_sort(lines):
    from collections import defaultdict

    counts = defaultdict(int)
    for line in lines:
        i = int(line)
        counts[i] += 1
    ranked = sorted(counts, key=counts.get, reverse=True)
    return ranked


def solve1(lines):
    ranked = count_and_sort(lines)
    return ranked[0] * ranked[1] * ranked[2]


def solve2(lines):
    ranked = count_and_sort(lines)
    return ranked[-1] * ranked[-2] * ranked[-3]


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
