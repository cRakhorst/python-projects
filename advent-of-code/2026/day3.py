file = 'advent-of-code/2026/inputs/day3.txt'
with open(file, 'r') as f:
    grid = f.read().splitlines()

def part1():
    rows = len(grid)
    cols = len(grid[0])

    squares = 0
    corners = set()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#":
                continue

            max_size = min(rows - r, cols - c) - 1

            for s in range(1, max_size + 1):
                if grid[r][c+s] == "#" and grid[r+s][c] == "#" and grid[r+s][c+s] == "#":
                    squares += 1
                    corners.update([(r, c), (r, c+s), (r+s, c), (r+s, c+s)])
    return squares

def part2():
    rows = len(grid)
    cols = len(grid[0])
    squares = 0

    def is_hash(r, c):
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] == "#"

    for r in range(rows):
        for c in range(cols):
            if not is_hash(r, c):
                continue

            for dr in range(rows):          # 0 or more down
                for dc in range(1, cols):   # at least 1 to the right
                    if (is_hash(r + dr, c + dc)
                            and is_hash(r + dr + dc, c + dc - dr)
                            and is_hash(r + dc, c - dr)):
                        squares += 1

    return squares

print("part 1: ", part1())
print("part 2: ", part2())