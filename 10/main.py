from collections import deque
from math import inf

def get_grids(lines):
    grids = []
    grid = []

    for line in lines:
        line = line.strip()

        if line == "":
            grids.append(grid)
            grid = []
            continue

        grid.append(list(line))

    grids.append(grid)

    return grids

def transpose(grid):
    columns = [[] for _ in range(len(grid[0]))]
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            columns[x].append(grid[y][x])

    return columns

def get_subgrids(grid):
    columns = transpose(grid)

    subgrids = []
    subgrid = [columns.pop(0)]

    for column in columns:
        if all(map(lambda tile: tile == "#", column)):
            subgrid.append(column)
            subgrids.append(transpose(subgrid))
            subgrid = []
            subgrid.append(column)
            continue

        subgrid.append(column)

    return subgrids

def print_grid(grid):
    for row in grid:
        print("".join(row))

def shortest_path(grid):
    height, width = len(grid), len(grid[0])
    print(width, height)
    visited = [[False] * width for _ in range(height)]

    # Observation: robots start in top left corner
    queue = deque()
    queue.append((1, 1, 0))

    while queue:
        x, y, instructions = queue.popleft()
        if not (0 <= x < width and 0 <= y < height) or visited[y][x] or grid[y][x] == "#":
            continue

        if grid[y][x] == "S":
            return instructions

        visited[y][x] = True

        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if abs(dx) + abs(dy) != 1:
                    continue
                
                queue.append((x + dx, y + dy, instructions + 1))

    return inf

def shortest_path_parallel(grids):
    # Observation: subgrids of a grid have the same dimensions
    # Observation: shelter "S" is always in bottom right corner
    # Assumption: shortest broadcast instruction prioritieses: (D|R) > (U|L)
    positions = [(1, 1) for _ in range(len(grids))]
    pass

# with open("input.txt") as file:
with open("demo.txt") as file:
    lines = file.readlines()
    grids = get_grids(lines)

    part_1 = 1

    for grid in grids:
        # print_grid(grid)

        # Observation: each grid contains seperate subgrids which are strictly vertically divided by a column of #
        subgrids = get_subgrids(grid)
        # print_grid(subgrids[2])
        minimum_instructions = sum(shortest_path(subgrid) for subgrid in subgrids)
        part_1 *= minimum_instructions

    print("part 1:", part_1)