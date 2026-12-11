from fractions import Fraction
from math import sqrt
from pathlib import Path
from time import perf_counter

def parse(lines: list[str])->dict[str,set[str]]:
    graph: dict[str,set[str]] = {}
    for line in lines:
        ident, connections = line.split("-")
        if ident not in graph:
            graph[ident] = set()
        neighbours = connections.split(",")
        for neighbour in neighbours:
            graph[ident].add(neighbour)
            if neighbour not in graph:
                graph[neighbour] = set()
            graph[neighbour].add(ident)
    return graph

def solve1(lines):
    graph = parse(lines)

    while len(graph) > 4:
        ring = []
        # pick a corner to start
        current_node = next((node for node, neighbours in graph.items() if len(neighbours) == 2), None)

        while current_node is not None:
            ring.append(current_node)
            neighbours = list(graph[current_node])
            next_node = None
            for n in neighbours:
                if n in ring:
                    continue
                if len(graph[n]) == 4:
                    continue
                next_node = n
                break
            current_node = next_node

        # whole outter ring has been found. Remove these nodes from the graph.
        for n in ring:
            neighbours = graph[n]
            for neighbour in neighbours:
                graph[neighbour].remove(n)
            del graph[n]
    if len(graph) == 1:
        return list(graph.keys())[0]

    raise Exception("more than one center")


def solve2(lines):
    wires = parse(lines)
    graph = {node: neighbours.copy() for node, neighbours in wires.items()}
    width = int(sqrt(len(graph)))
    grid = []
    for _ in range(width):
        grid.append([""]*width)

    # pick a corner to start
    current_node = next((node for node, neighbours in graph.items() if len(neighbours) == 2), None)
    second_choice = None
    x, y = 0, 0
    dx = 0
    dy = -1
    while len(graph) > 0:
        ring = []
        while current_node is not None:
            grid[x][y] = current_node
            ring.append(current_node)
            neighbours = list(graph[current_node])
            if len(neighbours) == 2:
                dx, dy = -dy, dx
            next_node = None
            for n in neighbours:
                if n in ring:
                    continue
                if len(graph[n]) == 4:
                    second_choice = n
                    continue
                if len(ring) == 1 and x > 0:
                    # The next inner-ring cell borders the completed ring above it.
                    if n not in wires[grid[x + dx][y - 1]]:
                        continue
                next_node = n
            if next_node:
                x += dx
                y += dy
            current_node = next_node
        # we've completed a loop and found no next node
        # use our second choice which should continue our spiral inwards
        x += -dy
        y += dx
        current_node = second_choice

        # whole outter ring has been found. Remove these nodes from the graph.
        for n in ring:
            neighbours = graph[n]
            for neighbour in neighbours:
                graph[neighbour].remove(n)
            del graph[n]

    coords = {}
    for x in range(width):
        for y in range(width):
            if grid[x][y] in ("1", "2", "3", "2026"):
                coords[grid[x][y]] = (x, y)

    if "2026" not in coords:
        return -1
    u = (coords["2"][0] - coords["1"][0], coords["2"][1] - coords["1"][1])
    v = (coords["3"][0] - coords["1"][0], coords["3"][1] - coords["1"][1])
    d = (coords["2026"][0] - coords["1"][0], coords["2026"][1] - coords["1"][1])

    # Solve d = a*u + b*v in grid coordinates.
    determinant = u[0] * v[1] - u[1] * v[0]
    a = Fraction(d[0] * v[1] - d[1] * v[0], determinant)
    b = Fraction(u[0] * d[1] - u[1] * d[0], determinant)

    # Take the same steps from light 1 in airfield coordinates.
    x1, y1 = 47, 30
    x2, y2 = 29, 59
    x3, y3 = 56, 35
    target_x = x1 + a * (x2 - x1) + b * (x3 - x1)
    target_y = y1 + a * (y2 - y1) + b * (y3 - y1)
    return f"{target_x},{target_y}"


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
