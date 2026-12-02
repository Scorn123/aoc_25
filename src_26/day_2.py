from utils.input_reader import *

COLORS = 6

def get_distance(start, end):
    dist = end-start
    if dist <= 0:
        dist += COLORS
    return dist

def get_pos(color):
    if color == "r":
        return 6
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

def solve(input):
    pos_input = []

    for c in input:
        pos_input.append(get_pos(c))

    pos_input = sorted(pos_input, reverse=True)

    total_distance = 0

    cur_pos = 0

    for c in pos_input:
        total_distance +=get_distance(cur_pos, c)
        cur_pos = c

    print(total_distance)


def main():
    test_input = ["vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
    input = read_input(2)[0]

    for i in test_input:
        solve(i)

    solve(input)

        

if __name__ == "__main__":
    main()