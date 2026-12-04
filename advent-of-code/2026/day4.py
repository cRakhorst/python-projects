file = 'advent-of-code/2026/inputs/day4.txt'
with open(file, 'r') as f:
    lines = [list(line) for line in f.read().splitlines()]

def find_length(chars):
    n = len(chars)
    for p in range(1, n + 1):
        pattern = ["?"] * p
        matches = True
        for i in range(n):
            if chars[i] == "?":
                continue
            j = i % p
            if pattern[j] == "?":
                pattern[j] = chars[i]
            elif pattern[j] != chars[i]:
                matches = False
                break
        if matches:
            return p
    return n

def part1():
    total = 0
    for chars in lines:
        total += find_length(chars)
    return total

def part2():
    combined = [c for chars in lines for c in chars]
    return find_length(combined)

print("answer part 1:", part1())
print("answer part 2:", part2())