from pathlib import Path
from time import perf_counter


def solve1(lines):
    graph = {}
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
    return -1


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
