from utils.input_reader import *

test_inputs = [
    # Example 1 - 1 square
    [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#"
    ],

    # Example 2 - 1 square
    [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#."
    ],

    # Example 3 - 1 square
    [
        "..#..",
        ".....",
        "#...#",
        ".....",
        "..#.."
    ],

    # Example 4 - 1 square
    [
        "....#..",
        ".......",
        "#......",
        ".......",
        "......#",
        ".......",
        "..#...."
    ],

    # Example 5 - 6 squares
    [
        "#..#..#",
        ".......",
        ".......",
        "#..#..#",
        ".......",
        ".......",
        "#..#..#"
    ],

    # Example 6 - 6 squares
    [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#.."
    ],

    # Example 7 - 5 squares
    [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#"
    ],

    # Example 8 - 196 squares
    [
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######",
        "#######"
    ]
]

expected_results = [
    1,    # Example 1
    1,    # Example 2
    1,    # Example 3
    1,    # Example 4
    6,    # Example 5
    6,    # Example 6
    5,    # Example 7
    196   # Example 8
]


def check_square(input, first, second):
    def is_tree(r, c):
        return (0 <= r < len(input)
            and 0 <= c < len(input[r])
            and input[r][c] == "#")

    dif_row = second[0] - first[0]
    dif_col = second[1] - first[1]

    squares = []

    # adjacent corners
    for sign in [1, -1]:
        r = -sign * dif_col
        c = sign * dif_row

        corners = [
            (first[0] + r, first[1] + c),
            (second[0] + r, second[1] + c)
        ]

        if all(is_tree(r, c) for r, c in corners):
            squares.append((first, second, *corners))

    # opposite corners
    if (dif_row + dif_col) % 2 == 0:
        corners = [
            (
                (first[0] + second[0] - dif_col) // 2,
                (first[1] + second[1] + dif_row) // 2
            ),
            (
                (first[0] + second[0] + dif_col) // 2,
                (first[1] + second[1] - dif_row) // 2
            )
        ]

        if all(is_tree(r, c) for r, c in corners):
            squares.append((first, second, *corners))

    return squares

def solve(input):
    trees = [
        (i, j)
        for i, row in enumerate(input)
        for j, c in enumerate(row)
        if c == "#"
    ]

    found_squares = set()

    for i, first in enumerate(trees):
        for second in trees[i + 1:]:
            squares = check_square(input, first, second)

            for square in squares:
                found_squares.add(tuple(sorted(square)))

    return len(found_squares)

def main():
    
    input = read_input(3)

    for i, grid in enumerate(test_inputs):
        result = solve(grid)
        print(f"Test {i + 1}: {result}, expected {expected_results[i]}")

    print(solve(input))

        

if __name__ == "__main__":
    main()