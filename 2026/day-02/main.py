from pathlib import Path
from time import perf_counter


def waypoints():
    while True:
        yield from "roygbv"


def best_waypoints(start="r"):
    order = "vbgyor"
    while order[0] != start:
        order = order[1:] + order[0]
    yield from order


def solve1(lines):
    program = lines[0]
    distance = 0
    waypoint = waypoints()
    next(waypoint)  # skip the first 'r'
    for instruction in program:
        while True:
            next_waypoint = next(waypoint)
            distance += 1
            if next_waypoint == instruction:
                break
    return distance


def solve2(lines):
    from collections import Counter

    program = lines[0]
    distance = 0
    waypoint = waypoints()
    current_waypoint = next(waypoint)
    # program order doesn't matter. Just use each instruction when its optimal
    # count how many of each instruction we have
    instructions = Counter(program)
    while instructions.total() > 0:
        jump = 6
        for next_best in best_waypoints(start=current_waypoint):
            if instructions[next_best] == 0:
                jump -= 1
                continue
            instructions[next_best] -= 1
            distance += jump
            for _ in range(jump):
                current_waypoint = next(waypoint)
            break
    return distance


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
