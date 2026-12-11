with open('advent-of-code/2026/inputs/day11.txt') as file:
    lines = [l[6:] for l in file.read().splitlines()]   # strip the "acc = " prefix

def part1():
    acc = 2026
    for line in lines:
        acc = eval(line + ' else acc' if ' if ' in line else line)
    return acc

def merge(ranges):
    ranges.sort()
    merged = [ranges[0]]
    for start, end in ranges[1:]:
        if start <= merged[-1][1] + 1:            # overlapping or touching
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

def part2():
    ranges = [[2026, 2026]]                       # values we want AFTER the last line
    for line in reversed(lines):
        if ' if ' in line:
            arg1, op, arg2, _, _, comp, carg = line.split()
            carg = int(carg)
        else:
            arg1, op, arg2 = line.split()
            comp = carg = None
        arg = int(arg2) if op == '+' else int(arg1)   # "acc + N" or "N - acc"

        new = []
        for start, end in ranges:
            # Case 1: the line did nothing (condition was false), value unchanged
            if comp == '<':                       # false when value >= carg
                lo = max(start, carg)
                if lo <= end:
                    new.append([lo, end])
            elif comp == '>':                     # false when value <= carg
                hi = min(end, carg)
                if start <= hi:
                    new.append([start, hi])

            # Case 2: the line applied; undo the operation to get the input range
            if op == '+':
                s, e = start - arg, end - arg
            else:
                s, e = arg - end, arg - start
            # ...but only if the condition was true for that input
            if comp == '<':
                e = min(e, carg - 1)
            elif comp == '>':
                s = max(s, carg + 1)
            if s <= e:
                new.append([s, e])

        ranges = merge(new)

    return sum(end - start + 1 for start, end in ranges)

print("answer part 1:", part1())
print("answer part 2:", part2())