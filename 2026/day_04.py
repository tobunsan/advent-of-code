"""Solution for Day 4 2026."""

from collections import defaultdict

import utils

FIXED = "roygbv"


def check_can_print(sub_instruction, instruction):
    instruction_len = len(instruction)
    sub_instruction_len = len(sub_instruction)

    slice_start = 0
    slice_end = sub_instruction_len
    can_print = True
    sub_instruction_replace = defaultdict(str)
    while slice_start < instruction_len:

        instruction_subsegment = instruction[slice_start:slice_end]

        for i, (a, b) in enumerate(zip(sub_instruction, instruction_subsegment)):
            if a in FIXED and b in FIXED and a != b:
                can_print = False
                break

            elif a == "?" and b in FIXED:
                if i not in sub_instruction_replace:
                    sub_instruction_replace[i] = b
                elif i in sub_instruction_replace and sub_instruction_replace[i] != b:
                    can_print = False
                    break
        if not can_print:
            break

        slice_start = slice_end
        slice_end = slice_end + sub_instruction_len

    return can_print


def fit_instruction(instruction):

    unique_clr = set(i for i in instruction if i in FIXED)
    unique_clr_len = len(unique_clr)

    if len(unique_clr) <= 1:
        return 1

    print_instruction = ""
    min_steps = unique_clr_len
    while print_instruction != instruction:

        sub_instruction = instruction[:min_steps]
        if check_can_print(sub_instruction, instruction):
            return min_steps

        min_steps += 1


@utils.timer
def main(data):

    part_1 = sum(fit_instruction(i) for i in data)

    joined_instruction = "".join(data)
    part_2 = fit_instruction(joined_instruction)

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(2026, 4)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 4, "Part 1", part_1)
    utils.print_solution(2026, 4, "Part 2", part_2)
