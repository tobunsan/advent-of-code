"""Solution for Day 5 2026."""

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

    return button_hash


def solve(data, part2=False):
    buttons_hash = build_buttons(data)
    possible_combi = list(buttons_hash.keys())
    visited = set()

    score_arr = [("0", 0)]
    while score_arr:
        curr_score, steps = score_arr.pop()

        if not part2 and (curr_score in visited or steps > 3):
            continue
        elif part2 and (str(curr_score) in visited or len(str(curr_score)) > 4):
            continue

        if not part2:
            visited.add((str(curr_score), steps))
        else:
            visited.add(str(curr_score))

        for c in possible_combi:
            next_score = buttons_hash[c](curr_score)
            score_arr.append((str(next_score), steps + 1))

    return (
        sum(set(int(i[0]) for i in visited))
        if not part2
        else sum(int(i) for i in visited)
    )


@utils.timer
def main(data):

    part_1 = solve(data)
    part_2 = solve(data, part2=True)

    return part_1, part_2


if __name__ == "__main__":

    data = utils.get_data(2026, 5)
    part_1, part_2 = main(data)

    utils.print_solution(2026, 5, "Part 1", part_1)
    utils.print_solution(2026, 5, "Part 2", part_2)
