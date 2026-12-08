from math import isqrt

file = 'advent-of-code/2026/inputs/day8.txt'
with open(file, 'r') as f:
    content = f.read()

data = {}
for line in content.splitlines():
    key, _, value = line.partition(":")
    data[key] = value.strip()

seed = data["Seed"]
start = int(data["Password start"])
length = int(data["Password length"])

def part1():
    s = seed
    n = 1
    while len(s) < start - 1 + length:
        part = s[n - 1 : 2 * n - 1]
        s += part[::-1]
        n += 1
    return s[start - 1 : start - 1 + length]

def char_at(i):
    while i >= len(seed):
        j = i - len(seed)
        n = (isqrt(8 * j + 1) + 1) // 2
        k = j - n * (n - 1) // 2
        i = 2 * n - 2 - k
    return seed[i]

def part2():
    first = start - 1 + 100000000000000
    return ''.join(char_at(i) for i in range(first, first + length))
    
print(part1())
print(part2())