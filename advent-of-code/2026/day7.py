from fractions import Fraction

file = 'advent-of-code/2026/inputs/day7.txt'
with open(file, 'r') as f:
    content = f.read()

# Every line becomes an equation: ({name: factor}, [x, y])
equations = []
for line in content.splitlines():
    words = line.split()
    if not words:
        continue
    name = words[0]
    if words[2] == 'at':
        terms, value = [(name, 1)], words[3]
    elif words[2] == 'between':     # 2*name - a - b = 0
        terms, value = [(name, 2), (words[3], -1), (words[5], -1)], '0,0'
    else:                           # name - start = offset
        terms, value = [(name, 1), (words[4], -1)], words[2]
    row = {}
    for n, factor in terms:
        row[n] = row.get(n, 0) + factor
    equations.append((row, [Fraction(v) for v in value.split(',')]))

uses = {}   # name -> equations that mention it
for i, (row, _) in enumerate(equations):
    for n in row:
        uses.setdefault(n, []).append(i)


def subtract(row, value, other_row, other_value, factor):
    for n, f in other_row.items():
        row[n] = row.get(n, 0) - factor * f
        if row[n] == 0:
            del row[n]
    for axis in (0, 1):
        value[axis] -= factor * other_value[axis]


def find(target):
    # 1. collect all equations connected to the target
    names, queue, selected = {target}, [target], set()
    while queue:
        for i in uses.get(queue.pop(), []):
            selected.add(i)
            for n in equations[i][0]:
                if n not in names:
                    names.add(n)
                    queue.append(n)

    # 2. solve them together (Gaussian elimination)
    solved = {}     # name -> (row, value)
    for i in sorted(selected, key=lambda i: len(equations[i][0])):
        row, value = dict(equations[i][0]), list(equations[i][1])
        for n in list(row):
            if n in solved and n in row:
                subtract(row, value, *solved[n], row[n])
        if not row:
            continue
        pivot = next(iter(row))
        factor = Fraction(row[pivot])
        row = {n: f / factor for n, f in row.items()}
        value = [v / factor for v in value]
        for other_row, other_value in solved.values():
            if pivot in other_row:
                subtract(other_row, other_value, row, value, other_row[pivot])
        solved[pivot] = (row, value)

    if target not in solved or len(solved[target][0]) != 1:
        raise ValueError(f'{target} is not determined by the input '
                         f'({len(selected)} lines are connected to it)')
    return tuple(int(v) if v.denominator == 1 else float(v)
                 for v in solved[target][1])


print(find("SHOVEL"))
print(find("X"))