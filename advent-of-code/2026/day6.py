from collections import defaultdict, deque

FILENAME = "advent-of-code/2026/inputs/day6.txt"
LIGHTS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
UNKNOWN = 2026


def parse_input(data):
    return [parse_row(row) for row in data if row.strip()]


def parse_row(row):
    start, end = row.split("-")
    return int(start), set(int(num) for num in end.split(","))


def create_grid(connections):
    grid = defaultdict(set)
    for l1, connected in connections:
        for l2 in connected:
            grid[l2].add(l1)
            grid[l1].add(l2)
    return grid


def find_corners(grid):
    return [light for light in grid if len(grid[light]) == 2]


def bfs(grid, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbour in grid[current]:
            if neighbour in distances:
                continue
            distances[neighbour] = distances[current] + 1
            queue.append(neighbour)
    return distances


def part_one(grid):
    corners = find_corners(grid)
    distances = [bfs(grid, corner) for corner in corners]
    for light in grid:
        if len({d[light] for d in distances}) == 1:
            return light


def make_position_function(grid):
    """Return a function giving each light a (row, col) in the grid's own frame."""
    corners = find_corners(grid)
    a = corners[0]
    dist_a = bfs(grid, a)

    # Of the other three corners, the two nearest are the ones on A's own
    # row and column. The farthest is the opposite corner. Which of the two
    # nearest we call B only transposes the grid, which the orientation
    # step fixes later.
    others = sorted((c for c in corners if c != a), key=lambda c: dist_a[c])
    b = others[0]
    dist_b = bfs(grid, b)
    width_minus_1 = dist_a[b]

    def position(light):
        # dA = r + c and dB = r + (W-1-c), so:
        col = (dist_a[light] - dist_b[light] + width_minus_1) // 2
        row = dist_a[light] - col
        return row, col

    return position


def part_two(grid, lights=LIGHTS, unknown=UNKNOWN):
    position = make_position_function(grid)
    results = set()

    # 8 orientations: swap the axes or not, flip each axis or not
    for swap in (False, True):
        for sign_x in (1, -1):
            for sign_y in (1, -1):

                def place(light):
                    r, c = position(light)
                    if swap:
                        r, c = c, r
                    return sign_x * r, sign_y * c

                # offset that puts light 1 on its target
                p1 = place(1)
                offset_x = lights[1][0] - p1[0]
                offset_y = lights[1][1] - p1[1]

                def final(light):
                    x, y = place(light)
                    return x + offset_x, y + offset_y

                if final(2) == lights[2] and final(3) == lights[3]:
                    results.add(final(unknown))

    if len(results) != 1:
        raise ValueError(f"Expected exactly one answer, got {results}")
    return results.pop()


def main():
    with open(FILENAME) as input_file:
        data = input_file.read().splitlines()
    connections = parse_input(data)
    grid = create_grid(connections)
    print(part_one(grid))
    x, y = part_two(grid)
    print(f"{x},{y}")


if __name__ == "__main__":
    main()