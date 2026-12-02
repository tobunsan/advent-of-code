"""Solution for Day 2 2026."""

from collections import Counter

import utils

MAPPING = ["r", "o", "y", "g", "b", "v"]
LENGTH = len(MAPPING)


def greedy_rearrange(data):
    counter = Counter(data)
    rearranged = ""

    curr_index = 0
    while any(counter.values()):
        for j in range(LENGTH, 0, -1):
            next_index = (j + curr_index) % LENGTH
            next_best = MAPPING[next_index]
            if counter[next_best]:
                counter[next_best] -= 1
                rearranged += next_best
                curr_index = MAPPING.index(next_best)
                break

    return rearranged


def solve(data, part2=False):

    str_data = greedy_rearrange(data[0]) if part2 else data[0]
    prev = 0
    result = 0
    for i in str_data:
        next_idx = MAPPING.index(i)
        result += (next_idx - prev) % LENGTH or LENGTH
        prev = next_idx

    return result


@utils.timer
def main(data):

    part_1 = solve(data)
    part_2 = solve(data, part2=True)

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(2)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 2, "Part 1", part_1)
    utils.print_solution(2026, 2, "Part 2", part_2)
