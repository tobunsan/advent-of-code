"""Solution for Day 1 2026."""

from collections import defaultdict
from functools import reduce
from operator import mul

import utils


@utils.timer
def main(data):

    hashmap = defaultdict(int)

    for i in data:
        hashmap[int(i)] += 1

    sorted_list = sorted(hashmap, key=lambda x: hashmap[x], reverse=True)

    part_1 = reduce(mul, sorted_list[:3])
    part_2 = reduce(mul, sorted_list[-3:])

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(1)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 1, "Part 1", part_1)
    utils.print_solution(2026, 1, "Part 2", part_2)
