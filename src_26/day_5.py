import re
from itertools import product
from collections import deque

input = "[oct] [bksp] [6] [*9] [1->9] [/3] [*7] [0->9] [3]"

test_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def parse(comb):

    d = 0

    for c in comb:
        if c == "oct":
            d = oct(d)
            d = int(d[2:])
        if c == "bksp":
            d = d // 10
        if len(c) == 1 and c[0].isdigit():
            d = d * 10 + int(c)
        if c[0] == "/":
            d //= int(c[1])
        if c[0] == "*":
            d *= int(c[1])
        if len(c) > 1 and c[0].isdigit():
            d = int(str(d).replace(c[0], c[3]))

    return d


def operate(c, d):

    if True:
        if c == "oct":
            d = oct(d)
            d = int(d[2:])
        if c == "bksp":
            d = d // 10
        if len(c) == 1 and c[0].isdigit():
            d = d * 10 + int(c)
        if c[0] == "/":
            d //= int(c[1])
        if c[0] == "*":
            d *= int(c[1])
        if len(c) > 1 and c[0].isdigit():
            d = int(str(d).replace(c[0], c[3]))

    return d


def solve_part_1(input):

    input = re.findall(r"\[(.*?)\]", input)
    comb = []

    for r in range(1, 4):
        comb.extend(product(input, repeat=r))

    comb = [list(c) for c in comb]

    d = set()

    for c in comb:
        d.add(parse(c))

    print(sorted(d))
    print(sum(d))


def solve_part_2(input):
    input = re.findall(r"\[(.*?)\]", input)

    s = {0}
    q = deque([0])

    while q:
        d = q.popleft()

        for c in input:
            new_d = operate(c, d)

            if new_d >= 10000:
                continue

            if new_d not in s:
                s.add(new_d)
                q.append(new_d)

    print(sorted(s))
    print(sum(s))


def main():
    # solve_part_2(test_input)
    solve_part_2(input)


if __name__ == "__main__":
    main()
