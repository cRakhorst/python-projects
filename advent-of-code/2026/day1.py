from collections import Counter

file = 'advent-of-code/2026/inputs/day1.txt'
with open(file, 'r') as f:
    content = f.read()

indexes = content.split("\n")

def part1():
    top3 = Counter(indexes).most_common(3)
    answer = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])
    return answer

def part2():
    counts = Counter(indexes)
    bottom3 = sorted(counts.items(), key=lambda item: item[1])[:3]
    answer = int(bottom3[0][0]) * int(bottom3[1][0]) * int(bottom3[2][0])
    return(answer)

print("answer part 1: ", part1())
print("answer part 2: ", part2())