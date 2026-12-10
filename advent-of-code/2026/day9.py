#!/bin/python3

import sys
from dataclasses import dataclass
from enum import Enum
from typing import List, Set, Tuple

sys.setrecursionlimit(100000)
FILE = sys.argv[1] if len(sys.argv) > 1 else "advent-of-code/2026/inputs/day9.txt"


def read_lines_to_maze() -> List[List[str]]:
    lines = []
    with open(FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            lines.append(list(line))

    return lines


def pretty_print_maze_state(maze_state):
    print("--- order is up down left right ---")
    for row in maze_state:
        for cell in row:
            print(cell, end=" ")
        print()
    print("--- order is up down left right ---")


def pretty_print_maze(maze):
    for row in maze:
        for cell in row:
            print(cell, end="")
        print()


def get(list, i):
    return list[i] if i >= 0 and i < len(list) else None


def get2(list, i, j):
    return (
        list[i][j] if i >= 0 and i < len(list) and j >= 0 and j < len(list[i]) else None
    )


class State(Enum):
    Unknown = 0
    Yes = 1
    No = 2

    def __str__(self):
        match self:
            case State.Unknown:
                val = "u"
            case State.Yes:
                val = "y"
            case State.No:
                val = "n"

        return f"{val}"


@dataclass
class Cell:
    up: State
    down: State
    left: State
    right: State

    def __str__(self):
        return f"{self.up}{self.down}{self.left}{self.right}"

    def num_unknowns(self) -> int:
        return sum(
            value == State.Unknown
            for value in (self.up, self.down, self.left, self.right)
        )

    def num_yes(self) -> int:
        return sum(
            value == State.Yes for value in (self.up, self.down, self.left, self.right)
        )

    def num_no(self) -> int:
        return sum(
            value == State.No for value in (self.up, self.down, self.left, self.right)
        )


def str_to_cell(val: str) -> Cell:
    match val:
        case "|":
            return Cell(State.Yes, State.Yes, State.No, State.No)
        case "-":
            return Cell(State.No, State.No, State.Yes, State.Yes)
        case "F":
            return Cell(State.No, State.Yes, State.No, State.Yes)
        case "7":
            return Cell(State.No, State.Yes, State.Yes, State.No)
        case "L":
            return Cell(State.Yes, State.No, State.No, State.Yes)
        case "J":
            return Cell(State.Yes, State.No, State.Yes, State.No)
        case ".":
            return Cell(State.Unknown, State.Unknown, State.Unknown, State.Unknown)
        case "#":
            return Cell(State.No, State.No, State.No, State.No)
        case _:
            raise ValueError(f"invalid maze char - {val}")


def cell_to_str(cell: Cell) -> str:
    up = cell.up
    down = cell.down
    left = cell.left
    right = cell.right

    if up == State.No and down == State.No and left == State.No and right == State.No:
        return "#"
    elif (
        up == State.Unknown
        or down == State.Unknown
        or left == State.Unknown
        or right == State.Unknown
    ):
        return "."
    elif up == State.No and down == State.No and left == State.No and right == State.No:
        return ""
    elif (
        up == State.Yes and down == State.Yes and left == State.No and right == State.No
    ):
        return "|"
    elif (
        up == State.No and down == State.No and left == State.Yes and right == State.Yes
    ):
        return "-"
    elif (
        up == State.No and down == State.Yes and left == State.No and right == State.Yes
    ):
        return "F"
    elif (
        up == State.No and down == State.Yes and left == State.Yes and right == State.No
    ):
        return "7"
    elif (
        up == State.Yes and down == State.No and left == State.No and right == State.Yes
    ):
        return "L"
    elif (
        up == State.Yes and down == State.No and left == State.Yes and right == State.No
    ):
        return "J"
    else:
        # For now fall back to an unknown...?
        return "."
        # raise ValueError(f"invalid cell - {cell}")


def solve_cell(cell: Cell) -> Cell:
    """Update a cell with 2 or less unknowns to what it must be."""

    num_yes = cell.num_yes()
    if num_yes != 2 and cell.num_no() != 2:
        raise ValueError("????")

    if num_yes == 2:
        default_cell = State.No
    else:
        default_cell = State.Yes

    up = default_cell if cell.up == State.Unknown else cell.up
    down = default_cell if cell.down == State.Unknown else cell.down
    left = default_cell if cell.left == State.Unknown else cell.left
    right = default_cell if cell.right == State.Unknown else cell.right

    return Cell(up, down, left, right)


def prefill_maze(maze: List[List[str]]):
    height = len(maze)
    width = len(maze[0])

    # Hard code the corners. I have some if statements for some tests though.
    if maze[0][0] == ".":
        maze[0][0] = "F"

    if maze[0][-1] == ".":
        maze[0][-1] = "7"

    if maze[-1][0] == ".":
        maze[-1][0] = "L"

    if maze[-1][-1] == ".":
        maze[-1][-1] = "J"

    # Crawl for places with obstructions on the edges - if there is one,
    # then it must be a corner piece facing away.
    for j in range(1, width - 1):
        if maze[0][j] == "#":
            if maze[0][j - 1] == ".":
                maze[0][j - 1] = "7"
            if maze[0][j + 1] == ".":
                maze[0][j + 1] = "F"

        if maze[-1][j] == "#":
            if maze[-1][j - 1] == ".":
                maze[-1][j - 1] = "J"
            if maze[-1][j + 1] == ".":
                maze[-1][j + 1] = "L"

    for i in range(1, height - 1):
        if maze[i][0] == "#":
            if maze[i - 1][0] == ".":
                maze[i - 1][0] = "L"
            if maze[i + 1][0] == ".":
                maze[i + 1][0] = "F"

        if maze[i][-1] == "#":
            if maze[i - 1][-1] == ".":
                maze[i - 1][-1] = "J"
            if maze[i + 1][-1] == ".":
                maze[i + 1][-1] = "7"


DIRECTIONS = (
    ("up", -1, 0, "down"),
    ("down", 1, 0, "up"),
    ("left", 0, -1, "right"),
    ("right", 0, 1, "left"),
)


def get_unknown_and_guaranteed_paths(
    maze_state: List[List[Cell]], y: int, x: int
) -> Tuple[List, List] | None:
    """
    For a given coordinate in the maze, check the neighbours for whether
    it must connect with the cell as there's an existing connection through
    the shared edge, or whether it could potentially serve as a connection
    as both sides are unknown, and thus could be explored.
    """

    cell = maze_state[y][x]
    forced_exits = []
    open_exits = []

    for side, dy, dx, opposite_side in DIRECTIONS:
        cell_side = getattr(cell, side)
        ny, nx = (y + dy, x + dx)
        neighbour = get2(maze_state, ny, nx)

        if neighbour is None:
            if cell_side == State.Yes:
                return None
            continue

        matching_neighbour_value = getattr(neighbour, opposite_side)
        if (
            cell_side != State.Unknown
            and matching_neighbour_value != State.Unknown
            and cell_side != matching_neighbour_value
        ):
            return None

        if cell_side == State.Yes or matching_neighbour_value == State.Yes:
            # Basically, if the shared edge is a Yes, then there must be a connection.
            forced_exits.append(side)
        elif cell_side == State.Unknown and matching_neighbour_value == State.Unknown:
            # Otherwise, if it's unknown on either side, it _might_ be a connection later
            # that we can walk to.
            open_exits.append(side)

    return forced_exits, open_exits


def check_loop(maze_state, target, start):
    """
    Check if there's any loop, walking from start
    to target using what's known in the state. This makes
    the assumption that source connects to target;
    as if so, then walking one more step would mean
    target goes to source, completing the cycle (note
    that we don't actually have the target or start
    complete, so we can't "walk" it yet).

    Note that also, a loop is bad! It means that the
    we would form an invalid cycle!
    """

    for _, dy, dx, opposite_side in DIRECTIONS:
        current = (start[0] + dy, start[1] + dx)
        if current == target:
            continue

        cell = get2(maze_state, current[0], current[1])
        if cell is None or cell_to_str(cell) in (".", "#"):
            continue
        if getattr(cell, opposite_side) != State.Yes:
            continue

        previous = start
        seen = set()
        while True:
            if current == target:
                return True
            if current in seen:
                break
            seen.add(current)

            cell = maze_state[current[0]][current[1]]
            if cell_to_str(cell) in (".", "#"):
                break

            next_position = None
            for next_side, next_dy, next_dx, next_opposite in DIRECTIONS:
                if getattr(cell, next_side) != State.Yes:
                    continue

                candidate = (current[0] + next_dy, current[1] + next_dx)
                if candidate == previous:
                    continue
                if candidate == target:
                    return True

                next_cell = get2(maze_state, *candidate)
                if (
                    next_cell is None
                    or cell_to_str(next_cell) in (".", "#")
                    or getattr(next_cell, next_opposite) != State.Yes
                ):
                    continue

                next_position = candidate
                break

            if next_position is None:
                break

            previous, current = (current, next_position)

    return False


def try_solve_maze_state(
    maze_state: List[List[Cell]], fill_all: bool, should_have_seen: int
) -> List[List[Cell]] | None:
    height = len(maze_state)
    width = len(maze_state[0])
    changes = 0

    unknowns: Set[Tuple[int, int]] = set()
    to_remove: Set[Tuple[int, int]] = set()

    for i in range(height):
        for j in range(width):
            if cell_to_str(maze_state[i][j]) == ".":
                unknowns.add((i, j))

    while True:
        for i, j in unknowns:
            curr = maze_state[i][j]
            if curr.num_unknowns() > 0 and (curr.num_no() == 2 or curr.num_yes() == 2):
                maze_state[i][j] = solve_cell(curr)
                to_remove.add((i, j))
                changes += 1
            else:
                # We want to try to reduce the number of unknowns.
                # If we can get it down to 2, then we solve. If not,
                # but we still reduced the unknown count, then that's
                # still okay, we'll try again next loop.
                if maze_state[i][j].up == State.Unknown:
                    top = get2(maze_state, i - 1, j)
                    if top is None:
                        maze_state[i][j].up = State.No
                        changes += 1
                    elif top.num_unknowns() == 0:
                        if top.down == State.No:
                            maze_state[i][j].up = State.No
                            changes += 1
                        elif top.down == State.Yes:
                            maze_state[i][j].up = State.Yes
                            changes += 1

                if maze_state[i][j].down == State.Unknown:
                    bottom = get2(maze_state, i + 1, j)
                    if bottom is None:
                        maze_state[i][j].down = State.No
                        changes += 1
                    elif bottom.num_unknowns() == 0:
                        if bottom.up == State.No:
                            maze_state[i][j].down = State.No
                            changes += 1
                        elif bottom.up == State.Yes:
                            maze_state[i][j].down = State.Yes
                            changes += 1

                if maze_state[i][j].left == State.Unknown:
                    left = get2(maze_state, i, j - 1)
                    if left is None:
                        maze_state[i][j].left = State.No
                        changes += 1
                    elif left.num_unknowns() == 0:
                        if left.right == State.No:
                            maze_state[i][j].left = State.No
                            changes += 1
                        elif left.right == State.Yes:
                            maze_state[i][j].left = State.Yes
                            changes += 1

                if maze_state[i][j].right == State.Unknown:
                    right = get2(maze_state, i, j + 1)
                    if right is None:
                        maze_state[i][j].right = State.No
                        changes += 1
                    elif right.num_unknowns() == 0:
                        if right.left == State.No:
                            maze_state[i][j].right = State.No
                            changes += 1
                        elif right.left == State.Yes:
                            maze_state[i][j].right = State.Yes
                            changes += 1

            if cell_to_str(maze_state[i][j]) != ".":
                to_remove.add((i, j))

        if changes == 0:
            # If fill_all is set (part 2), then we need to fill EVERYTHING, and
            # the final result must be a loop.

            if not fill_all:
                return maze_state

            if len(unknowns) == 0:
                if verify_finished_maze(maze_state, should_have_seen):
                    return maze_state
                return None

            # If not, then we still have more to check.
            # We do some additional post-processing here to try
            # and narrow things down. What we can do is take a point,
            # and if it has a confirmed connection and there's more than
            # one neighbouring unknown spot, check each direction
            # to see if going there would form a loop - if it does, it's
            # invalid.
            for y, x in unknowns:
                cell = maze_state[y][x]
                cell_changed = False
                paths = get_unknown_and_guaranteed_paths(maze_state, y, x)
                if paths is None:
                    return None

                unknown_paths, guaranteed_paths = paths

                # If there's 3 or more unknowns, then it's impossible for us to
                # know at the moment.
                if len(unknown_paths) > 2:
                    return None

                # Try setting an unknown side in unknown_paths for the cell
                # and neighbour where it is valid.
                for side in unknown_paths:
                    dy, dx, opposite_side = next(
                        (dy, dx, opposite_side)
                        for (direction, dy, dx, opposite_side) in DIRECTIONS
                        if direction == side
                    )
                    neighbour = get2(maze_state, y + dy, x + dx)

                    # Abort if this is hit since that means you ran into a wall :/
                    if neighbour is None:
                        return None

                    cell_side = getattr(cell, side)
                    neighbour_side = getattr(neighbour, opposite_side)

                    if cell_side != State.Yes or neighbour_side != State.Yes:
                        setattr(cell, side, State.Yes)
                        setattr(neighbour, opposite_side, State.Yes)
                        changes += 1
                        cell_changed = True
                        break

                if cell_changed or (
                    len(unknown_paths) != 1 or len(guaranteed_paths) != 2
                ):
                    continue

                invalid_directions = []
                valid_directions = []

                # Starting from the known good path, try to do a walk from
                # the current cell to the known good cell (in the opposite direction).
                # If we somehow end up back at the start, then we must have
                # made a cycle, which is no good... but that's okay, it just
                # means we now know what _can't_ be right, and we can limit
                # what trace type can go there!
                for side in guaranteed_paths:
                    dy, dx, opposite_side = next(
                        (dy, dx, opposite_side)
                        for direction, dy, dx, opposite_side in DIRECTIONS
                        if direction == side
                    )
                    neighbour = (y + dy, x + dx)
                    if check_loop(maze_state, (y, x), neighbour):
                        invalid_directions.append((side, neighbour, opposite_side))
                    else:
                        valid_directions.append((side, neighbour, opposite_side))

                if not valid_directions:
                    return None

                # If it lead to a cycle, it MUST be invalid.
                for side, neighbour, opposite_side in invalid_directions:
                    cell = maze_state[y][x]
                    neighbour = maze_state[neighbour[0]][neighbour[1]]
                    setattr(cell, side, State.No)
                    setattr(neighbour, opposite_side, State.No)
                    changes += 1

                # Likewise, if we did not get a cycle, then our guess
                # is right, and we can mark this as a valid side! Note
                # we leave the actual setting of trace value to the next
                # loop start.
                if len(valid_directions) == 1:
                    side, neighbour, opposite_side = valid_directions[0]
                    cell = maze_state[y][x]
                    neighbour = maze_state[neighbour[0]][neighbour[1]]
                    setattr(cell, side, State.Yes)
                    setattr(neighbour, opposite_side, State.Yes)
                    changes += 1

        changes = 0
        unknowns.difference_update(to_remove)
        to_remove.clear()


def fill_maze(
    maze: List[List[str]], fill_all=False, should_have_seen=0
) -> List[List[Cell]] | None:
    height = len(maze)
    width = len(maze[0])
    prefill_maze(maze)

    maze_state: List[List[Cell]] = []

    for i in range(height):
        row = []
        for j in range(width):
            row.append(str_to_cell(maze[i][j]))
        maze_state.append(row)

    return try_solve_maze_state(maze_state, fill_all, should_have_seen)


def convert_maze_state(maze_state, maze):
    for i in range(len(maze_state)):
        for j in range(len(maze_state[0])):
            try:
                maze[i][j] = cell_to_str(maze_state[i][j])
            except ValueError as e:
                raise ValueError(f"error {e} at {i, j}")


def get_maze_from_state(maze_state):
    height = len(maze_state)
    width = len(maze_state[0])
    maze: List[List[str]] = []

    for i in range(height):
        row = []
        for j in range(width):
            row.append(cell_to_str(maze_state[i][j]))
        maze.append(row)

    return maze


def score_maze(maze) -> int:
    result = 0
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            curr = maze[i][j]
            factor = 1 + i + (j * 1000)
            score = 0
            match curr:
                case "|":
                    score += 2
                case "-":
                    score += 3
                case "F":
                    score += 5
                case "7":
                    score += 7
                case "L":
                    score += 11
                case "J":
                    score += 13
                case ".":
                    pass
                case "#":
                    pass
                case _:
                    raise ValueError(f"invalid maze char - {curr}")
            result += score * factor
    return result


def verify_finished_maze(maze_state, should_have_seen):
    """Just walk the entire maze basically from 0, 0; if it reaches 0, 0 again and walks every non-obstruction, then we must have done it."""

    seen = set()
    to_visit = [(0, 0)]

    while to_visit:
        y, x = to_visit.pop()
        seen.add((y, x))

        deltas = []

        match cell_to_str(maze_state[y][x]):
            case "|":
                deltas = [(-1, 0), (1, 0)]
            case "-":
                deltas = [(0, -1), (0, 1)]
            case "F":
                deltas = [(1, 0), (0, 1)]
            case "7":
                deltas = [(1, 0), (0, -1)]
            case "L":
                deltas = [(-1, 0), (0, 1)]
            case "J":
                deltas = [(-1, 0), (0, -1)]
            case ".":
                return False
            case "#":
                return False
            case _:
                raise ValueError(f"invalid maze char")

        for dy, dx in deltas:
            ny, nx = dy + y, dx + x

            if not (
                ny >= 0 and ny < len(maze_state) and nx >= 0 and nx < len(maze_state[0])
            ):
                # It's invalid if this happens, you're walking into a wall.
                return False

            candidate: Cell = maze_state[ny][nx]

            # We have to ensure that the direction we're moving is valid.
            if dy < 0 and candidate.down != State.Yes:
                # For example, if we're moving up, the candidate cell must accept
                # us moving up.
                return False
            if dy > 0 and candidate.up != State.Yes:
                return False
            if dx < 0 and candidate.right != State.Yes:
                return False
            if dx > 0 and candidate.left != State.Yes:
                return False

            if (ny, nx) in seen:
                continue

            to_visit.append((ny, nx))

    return len(seen) == should_have_seen


def part_one():
    maze = read_lines_to_maze()
    answer = 0

    # Shapes:
    # - # (obstruction)
    # - . (damaged trace)
    # - | (vertical trace)
    # - - (horizontal)
    # - F / 7 / L / J (corner)
    #
    # We also know that all tiles connect EXACTLY two directions.

    # I'm guessing we're going to have to solve everything later...
    # probably the assumption of exactly 2 won't hold?
    # But for now we only need to solve... parts of it? We can assume
    # corners? Or maybe BFS/DFS is actually needed.

    maze_state = fill_maze(maze)

    # pretty_print_maze_state(maze_state)

    convert_maze_state(maze_state, maze)

    # pretty_print_maze(maze)

    answer = score_maze(maze)

    print(f"Part 1: {answer}")


def part_two():
    maze = read_lines_to_maze()
    answer = 0

    num_non_obstructions = 0
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if maze[i][j] != "#":
                num_non_obstructions += 1

    maze_state = fill_maze(maze, fill_all=True, should_have_seen=num_non_obstructions)
    if maze_state is None:
        print("maze state is none...")
        return
    convert_maze_state(maze_state, maze)
    # pretty_print_maze(maze)

    answer = score_maze(maze)

    print(f"Part 2: {answer}")


part_one()
part_two()
