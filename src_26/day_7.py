from utils.input_reader import *
import sympy as sp


test_input = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and X",
    "E is between G and A",
]


def find_co(key, d):
    code = d[key]

    if code[1] == "at":
        co = code[2].split(",")
        return (int(co[0]), int(co[1]))
    if code[1] == "between":
        co_1 = find_co(code[2], d)
        co_2 = find_co(code[4], d)
        return ((co_1[0] + co_2[0]) // 2, (co_1[1] + co_2[1]) // 2)

    offset = code[1].split(",")
    co = find_co(code[3], d)

    return (co[0] + int(offset[0]), co[1] + int(offset[1]))


def construct_dict(input):
    di = {}

    for l in input:
        l = l.split(" ")
        di[l[0]] = l[1:]

    return di


def s_to_co(s):
    s = s.split(",")
    return int(s[0]), int(s[1])


def solve_matrix(A, bx, by, i):
    sol_x, _ = A.gauss_jordan_solve(sp.Matrix(bx))
    sol_y, _ = A.gauss_jordan_solve(sp.Matrix(by))

    x = sp.simplify(sol_x[i])
    y = sp.simplify(sol_y[i])

    if x.free_symbols or y.free_symbols:
        return None

    return int(x), int(y)


def construct_matrix(n, eq):
    idx = {n: i for i, n in enumerate(n)}

    A = sp.MutableSparseMatrix(len(eq), len(n), {})

    bx = []
    by = []

    for r, (coe, (x, y)) in enumerate(eq):
        for name, value in coe.items():
            A[r, idx[name]] = value
        bx.append(x)
        by.append(y)

    return A, bx, by, idx


def extract_info(input):
    n = set()

    eq = []

    for l in input:
        l = l.split(" ")
        if l[2] == "at":
            n.add(l[0])
            eq.append(({l[0]: 1}, s_to_co(l[3])))
        elif l[2] == "between":
            n.add(l[3])
            n.add(l[0])
            n.add(l[5])
            eq.append(({l[5]: -1, l[0]: 2, l[3]: -1}, (0, 0)))
        else:
            n.add(l[0])
            n.add(l[4])
            eq.append(({l[0]: 1, l[4]: -1}, s_to_co(l[2])))

    return n, eq


def solve(input):
    d = construct_dict(input)

    print(find_co("SHOVEL", d))


def solve_2(input):
    n, eq = extract_info(input)
    A, bx, by, idx = construct_matrix(n, eq)

    print(solve_matrix(A, bx, by, idx["X"]))


def main():
    input = read_input(7)
    solve_2(input)
    # solve_2(test_input)
    # solve(test_input)


if __name__ == "__main__":
    main()
