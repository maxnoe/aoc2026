from collections import Counter
from aoc import get_input

COLORS = "roygbv"
N_COLORS = len(COLORS)
INDICES = {c: i for i, c in enumerate(COLORS)}



def part1(commands: str):
    pos = 0

    for command in commands:
        idx_current = pos % N_COLORS
        current = COLORS[idx_current]
        idx_command = INDICES[command]
        diff = idx_command - idx_current

        if diff <= 0:
            pos += N_COLORS + diff
        else :
            pos += diff

    return pos


def part2(commands: str):
    pos = 0

    counts = Counter(commands)

    for i in range(len(commands)):
        for step in range(N_COLORS, 0, -1):
            idx = (pos + step) % N_COLORS
            color = COLORS[idx]
            if counts[color] > 0:
                counts[color] -= 1
                pos += step
                break
    return pos

def main():
    commands = get_input(2).strip()
    print(part1(commands))
    print(part2(commands))


if __name__ == "__main__":
    main()
