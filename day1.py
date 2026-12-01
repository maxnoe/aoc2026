from aoc import get_input
from collections import Counter
from functools import reduce
from operator import mul


if __name__ == "__main__":
    inp = [int(l) for l in get_input(1).strip().splitlines()]
    counter = Counter(inp)

    most_common = [k for k, v in counter.most_common(3)]
    part1 = reduce(mul, most_common, 1)
    print(part1)

    least_common = [k for k, v in counter.most_common()[-3:]]
    part2 = reduce(mul, least_common, 1)
    print(part2)

