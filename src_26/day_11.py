from utils.input_reader import *
import time

test_input = [
"acc = acc + 48 if acc < 460",
"acc = 1538 - acc",
"acc = 2109 - acc if acc > 1055",
"acc = acc + 513",
"acc = acc + -8 if acc > 1554",
"acc = 3937 - acc",
"acc = 4773 - acc if acc > 2385",
"acc = acc + 1 if acc > 2380",
"acc = 4765 - acc if acc < 2382",
"acc = acc + -1 if acc < 2384",
"acc = 4769 - acc if acc < 2385",
"acc = acc + -359"
]

def parse_operation(ins):
    ins = ins.split(" ")[2:]
    left, op, right = ins[:3]

    if left == "acc":
        a = 1
        b = int(right) * (1 if op == "+" else -1)
    else:
        a = -1
        b = int(left)

    condition = None

    if len(ins) > 3:
        condition = (ins[5], int(ins[6]))

    return (a, b, condition)

def comb_unco(op1, op2):
    a1, b1, _ = op1
    a2, b2, _ = op2

    return (
        a2 * a1,
        a2 * b1 + b2,
        None
    )

def normalize(intervals):
    if not intervals:
        return []

    intervals.sort()
    result = [intervals[0]]

    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = result[-1]

        if lo <= prev_hi + 1:
            result[-1] = (prev_lo, max(prev_hi, hi))
        else:
            result.append((lo, hi))

    return result

def intersect(interval, bounds):
    lo = max(interval[0], bounds[0])
    hi = min(interval[1], bounds[1])

    if lo <= hi:
        return (lo, hi)

    return None

def reverse_operation(inter, operation):
    a, b, condition = operation

    result = []

    for lo, hi in inter:

        if a == 1:
            ex = (lo - b, hi - b)
        else:
            ex = (b - hi, b - lo)

        if condition is None:
            result.append(ex)
            continue

        operator, threshold = condition

        if operator == '<':
            part = intersect(ex, (-float('inf'), threshold - 1))

            skipped = intersect((lo, hi), (threshold, float('inf')))

        else:
            part = intersect(ex, (threshold + 1, float('inf')))

            skipped = intersect((lo, hi), (-float('inf'), threshold))

        if part:
            result.append(part)

        if skipped:
            result.append(skipped)

    return normalize(result)


def parse_input(input):
    s_input = []
    l = None
    
    for ins in input:
        op = parse_operation(ins)
        if l is None:
            l = op
            continue

        if l[2] is not None:
            s_input.append(l)
            l = op
            continue
        if op[2] is not None:
            s_input.append(l)
            l = op
            continue
        l = comb_unco(l , op)

    s_input.append(l)
    
    return s_input

def solve(input):
    ops = parse_input(input)
    print(len(ops))
    intervals = [(2026, 2026)]

    for i, op in enumerate(reversed(ops)):
        start = time.time()
        intervals = reverse_operation(intervals, op)
        print(f"Step: {i}, len values: {len(intervals)}, took {time.time()-start}")

    ids = 0

    for i in intervals:
        ids += i[1] - i[0] + 1

    print(f"Total ids {ids}")

def main():
    input = read_input(11)
    solve(input)
    

if __name__ == "__main__":
    main()
