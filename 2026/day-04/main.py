import itertools
from pathlib import Path
from time import perf_counter

def solve1_barcode(barcode):
    instruction_set = set(barcode)
    instruction_set.discard('?')
    # special case - the barcode is all ? or only has one distinct instruction (other than ?
    if len(instruction_set) == 0 or len(instruction_set) == 1:
        return 1
    instruction_count = len(instruction_set) # minimum is the number of distinct instructions
    while instruction_count <= len(barcode):
        # split the barcode into rows of instruction_count length
        # o??v???y becomes
        # o??
        # v??
        # ?y
        # if every resulting column contains a single character (? being wild)
        # then instruction_count is the shortest strong period
        # for this example it is 5
        # 4 has v+y in col 4
        # o??v
        # ???y

        # 5 works
        # o??v?
        # ??y
        rows = itertools.batched(barcode, instruction_count)
        ok = True
        for column in itertools.zip_longest(*rows):
            s = set(column)
            s.discard('?')
            s.discard(None)
            if len(s) > 1:
                ok = False
                break
        if ok:
            return instruction_count
        instruction_count += 1


def solve1(lines):
    return sum([solve1_barcode(line) for line in lines])


def solve2(lines):
    return solve1_barcode("".join(lines))


if __name__ == "__main__":
    lines = Path(__file__).with_name("input.txt").read_text().splitlines()
    for part, solve in enumerate((solve1, solve2), start=1):
        start = perf_counter()
        answer = solve(lines)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"Part {part}: {answer} ({elapsed_ms:.3f} ms)")
