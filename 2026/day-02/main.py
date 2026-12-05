from pathlib import Path
from time import perf_counter


def waypoints():
    while True:
        yield from "roygbv"


def solve1(lines):
    program = lines[0]
    distance = 0
    waypoint = waypoints()
    next(waypoint)  # skip the first 'r'
    for instruction in program:
        while True:
            next_waypoint = next(waypoint)
            print(instruction, next_waypoint)
            distance += 1
            if next_waypoint == instruction:
                break
    return distance


def solve2(lines):
    return -1


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
