from typing import Callable
import itertools
from pathlib import Path
from time import perf_counter

from functools import partial, Placeholder
from collections import deque

def parse(lines: list[str])->list[str]:
    line = lines[0]
    return [button[1:-1] for button in line.split()]

def append(n: str, a: str)->str:
    return str(int(n)*10 + int(a))

def mul(n: str, a: str)->str:
    return str(int(n) * int(a))

def div(n: str, a: str)->str:
    return str(int(n) // int(a))

def oct(n: str)->str:
    return "{0:o}".format(int(n))

def bksp(n: str)->str:
    if len(n) == 1:
        return "0"
    return n[0:-1]

def replace(n: str, a: str, b: str)->str:
    return n.replace(a, b)

def create_functions(buttons: list[str])->list[Callable]:
    button_funcs: list[Callable] = []
    for button in buttons:
        if button[0] == '*':
            button_funcs.append(partial(mul, Placeholder, button[1:])) # ty: ignore[invalid-argument-type]
        elif button[0] == '/':
            button_funcs.append(partial(div, Placeholder, button[1:])) # ty: ignore[invalid-argument-type]
        elif button[0] == 'o':
            button_funcs.append(oct)
        elif button[0] == 'b':
            button_funcs.append(bksp)
        elif "->" in button:
            button_funcs.append(partial(replace, Placeholder, button[0], button[3])) # ty: ignore[invalid-argument-type]
        else:
            button_funcs.append(partial(append, Placeholder, button[0])) # ty: ignore[invalid-argument-type]
    return button_funcs

def next_item(q: deque[str]) -> str | None:
    try:
        v = q.popleft()
    except IndexError:
        return None
    return v

def solve1(lines):
    buttons = parse(lines)
    button_funcs = create_functions(buttons)
    results = set() 
    for f1,f2,f3 in itertools.product(button_funcs, repeat=3):
        results.add(f3(f2(f1("0"))))
    return sum([int(r) for r in results]) 


def solve2(lines):
    buttons = parse(lines)
    button_funcs = create_functions(buttons)
    results = {"0", } 
    queue = deque(results)
    # treat as a graph and do BFS
    # button_funcs are possible edges from one value to the next
    while (cur_val := next_item(queue)) is not None:
        for f in button_funcs:
            new_val = f(cur_val)
            if len(new_val) <= 4 and new_val not in results:
                queue.append(new_val)
                results.add(new_val)
    return sum([int(r) for r in results]) 


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
