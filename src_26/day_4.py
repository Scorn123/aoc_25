from utils.input_reader import *

COLORS = 6


def get_distance(start, end):
    dist = end - start
    if dist <= 0:
        dist += COLORS
    return dist


def get_pos(color):
    if color == "r":
        return 0
    if color == "o":
        return 1
    if color == "y":
        return 2
    if color == "g":
        return 3
    if color == "b":
        return 4
    if color == "v":
        return 5


def get_q_groups(text):
    qs = [i for i, char in enumerate(text) if char == "?"]
    groups = []

    for q in qs:
        if groups and q == groups[-1][-1] + 1:
            groups[-1].append(q)
        else:
            groups.append([q])

    return groups


def solve(input):

    changes = 1
    last_c = "?"

    for c in input:
        if c == "?":
            continue
        if last_c == "?":
            last_c = c
            continue

        changes += min(
            [
                (get_pos(c) - get_pos(last_c)) % COLORS,
                (-get_pos(c) + get_pos(last_c)) % COLORS,
            ]
        )
        last_c = c

    print(changes)


def main():
    test_input = ["o??v???y", "??bg?v??", "??b?????", "rrr", "???"]
    input = read_input(2)[0]

    for i in test_input:
        solve(i)

    # solve(input)


if __name__ == "__main__":
    main()
