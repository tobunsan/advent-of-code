"""Solution for Day 3 2026."""

from collections import defaultdict
from functools import reduce
from itertools import chain, combinations

import utils

# get combinations
# for each dot, get its 2 pair as top left to right
# determine if drawing the sqquare cover 4 dot or not


def get_combinations(sq_hash):
    all_arr = list(chain.from_iterable([[(r, c) for c in sq_hash[r]] for r in sq_hash]))

    result = 0
    for i, point in enumerate(all_arr):
        combi = [(point, pair) for pair in all_arr[i + 1 :]]

        for a, b in combi:
            r1, c1 = a
            r2, c2 = b

            if c1 >= c2 or r1 > r2:
                continue

            step_1 = c2 - c1
            step_2 = r2 - r1

            assert c1 + step_1 == c2, "steps doessnt meet second sq"
            assert r1 + step_2 == r2, "steps doessnt meet second sq"

            r3, c3 = r2 + step_1, c2 - step_2
            r4, c4 = r3 - step_2, c3 - step_1

            if (r3, c3) in all_arr and (r4, c4) in all_arr:
                result += 1

    return result


def part1(sq_hash):
    result = 0
    for k, v in sq_hash.items():
        for row_idx, row in enumerate(v):
            for r in v[row_idx + 1 :]:
                row_diff = r - row

                if (
                    k + row_diff in sq_hash
                    and (r in sq_hash[k + row_diff])
                    and (row in sq_hash[k + row_diff])
                ):
                    result += 1
    return result


def solve(data, part2=False):
    sq_hash = defaultdict(list)

    for r, i in enumerate(data):
        tree_row = [c for c, j in enumerate(i) if j == "#"]
        sq_hash[r] = tree_row

    result = part1(sq_hash) if not part2 else get_combinations(sq_hash)

    return result


@utils.timer
def main(data):

    part_1 = solve(data)
    part_2 = solve(data, True)

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(3)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 3, "Part 1", part_1)
    utils.print_solution(2026, 3, "Part 2", part_2)
