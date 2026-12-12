from dataclasses import dataclass
from enum import Enum, auto
from pathlib import Path
from time import perf_counter


class InstructionType(Enum):
    AT = auto()
    RELATIVE = auto()
    BETWEEN = auto()


@dataclass
class Coords:
    x: int
    y: int


def parse_coords(c: str) -> Coords:
    split = c.partition(",")
    x = int(split[0])
    y = int(split[2])
    return Coords(x, y)


class Instruction:
    def __init__(
        self,
        name: str,
        instruction_type: InstructionType,
        location: Coords | None,
        delta: Coords | None,
        neighbour1: str | None,
        neighbour2: str | None,
    ):
        self.name = name
        self.type = instruction_type
        self.delta = None
        self.location = None
        self.n1 = None
        self.n2 = None

        if self.type == InstructionType.AT:
            self.location = location
        elif self.type == InstructionType.BETWEEN:
            self.n1 = neighbour1
            self.n2 = neighbour2
        else:
            self.delta = delta
            self.n1 = neighbour1

    def __repr__(self):
        return f"Instruction({self.name=}, {self.type=}, {self.location=}, {self.delta=}, {self.n1=}, {self.n2=})"

    @classmethod
    def from_string(cls, s: str):
        n1 = None
        n2 = None
        location = None
        delta = None

        split = s.split()
        name = split[0]
        if split[2] == "at":
            t = InstructionType.AT
            location = parse_coords(split[3])
        elif split[2] == "between":
            t = InstructionType.BETWEEN
            n1 = split[3]
            n2 = split[5]
        else:
            t = InstructionType.RELATIVE
            delta = parse_coords(split[2])
            n1 = split[4]
        return cls(
            name=name,
            instruction_type=t,
            location=location,
            delta=delta,
            neighbour1=n1,
            neighbour2=n2,
        )

    def resolve(self, others: dict[str, "Instruction"]) -> Coords:
        if self.type == InstructionType.AT:
            c = self.location
        elif self.type == InstructionType.RELATIVE:
            n_coord = others[self.n1].resolve(others)
            c = Coords(n_coord.x + self.delta.x, n_coord.y + self.delta.y)
        elif self.type == InstructionType.BETWEEN:
            n1_coord = others[self.n1].resolve(others)
            n2_coord = others[self.n2].resolve(others)
            x = (n2_coord.x + n1_coord.x) // 2
            y = (n2_coord.y + n1_coord.y) // 2
            c = Coords(x, y)
        else:
            c = Coords(None, None)
        print(f"Resolved {self.name} to {c}")
        return c


def solve1(lines):
    instructions = {}
    for line in lines:
        i = Instruction.from_string(line)
        instructions[i.name] = i

    shovel = instructions["SHOVEL"].resolve(instructions)
    return shovel.x, shovel.y


def solve2(lines):
    return -1


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
