from collections import Counter
from aoc import get_input


def part1(forest: list[str]):
    squares = 0
    n_rows = len(forest)
    n_cols = len(forest[0])

    for i in range(n_rows):
        for j in range(n_cols):
            if forest[i][j] == ".":
                continue

            max_size = min(n_rows - i, n_cols - j)
            for size in range(1, max_size):
                is_square = (
                    forest[i + size][j] == '#'
                    and forest[i][j + size] == "#"
                    and forest[i + size][j + size] == "#"
                )
                squares += is_square

    return squares


def rotations(forest, i, j, n_rows, n_cols):
    squares = 0
    for size in range(1, n_rows):

        for dx in range(0, size):
            dy = size - dx

            try:
                if i - dy < 0:
                    continue

                squares += (
                    forest[i + dx][j + dy] == '#'
                    and forest[i - dy][j + dx] == "#"
                    and forest[i + dx - dy][j + dx + dy] == "#"
                )
            except IndexError:
                pass

    return squares


def part2(forest: list[str]):
    squares = 0
    n_rows = len(forest)
    n_cols = len(forest[0])

    for i in range(n_rows):
        for j in range(n_cols):
            if forest[i][j] == ".":
                continue
            squares += rotations(forest, i, j, n_rows, n_cols)

    return squares

def main():
    forest = get_input(3).strip().splitlines()
    print(part1(forest))
    print(part2(forest))


test_input = """
#######
#######
#######
#######
#######
#######
#######
"""


def test_part2():
    forest = [l.strip() for l in test_input.strip().splitlines()]
    assert part2(forest) == 196


if __name__ == "__main__":
    main()
