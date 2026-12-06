"""Solution for Day 5 2026."""

from itertools import chain, product

import utils


def build_buttons(data):

    buttons_arr: list[str] = map(lambda x: x.strip("[]"), data[0].split(" "))

    button_hash = dict()
    starting_key = []
    for b in buttons_arr:
        if b == "oct":
            button_hash[b] = lambda x: int(oct(int(x))[2:]) if x else "0"
        elif b == "bksp":
            button_hash[b] = lambda x: str(x)[:-1] if len(str(x)) > 1 else "0"
        elif "*" in b:
            r = b.strip("*")
            button_hash[b] = lambda x, m=r: int(x) * int(m)
        elif "/" in b:
            r = b.strip("/")
            button_hash[b] = lambda x, d=r: int(x) // int(d)
        elif "->" in b:
            l, r = b.split("->")
            button_hash[b] = lambda x, l=l, r=r: str(x).replace(l, r)
        else:
            starting_key.append(b)
            button_hash[b] = lambda x, digit=b: (
                str(x) + digit if str(x) != "0" else digit
            )

    return button_hash, starting_key


@utils.timer
def main(data):

    buttons_hash, starting_key = build_buttons(data)
    possible_combi = chain.from_iterable(
        product(buttons_hash.keys(), repeat=i) for i in range(1, 4)
    )

    result = set()

    print(buttons_hash)
    for combi in possible_combi:
        print(combi)
        sub_result = 0
        for b in combi:
            # print("running", b, buttons_hash[b](0))
            sub_result = buttons_hash[b](sub_result)
            print("after", b, "this result", sub_result)

        print("new result", sub_result)
        if sub_result:
            result.add(int(sub_result))

    print(sorted(result))
    print(sum(result))
    part_1 = sum(result)
    part_2 = None

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(2026, 5)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 5, "Part 1", part_1)
    utils.print_solution(2026, 5, "Part 2", part_2)
