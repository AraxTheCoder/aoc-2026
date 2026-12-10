from collections import deque
from math import inf
import heapq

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

def print_grid(grid, number: bool = False):
    print()
    for row in grid:
        if number:
            print("".join(map(lambda item: f"{item}".center(5), row)))
        else:
            print("".join(row))
    print()

def shortest_path(grid):
    height, width = len(grid), len(grid[0])
    # print(width, height)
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

def get_distance_field(grid):
    width, height = len(grid[0]), len(grid)
    distance_field = [[inf] * width for _ in range(height)]
    shelter_position = (width - 2, height - 2)

    queue = deque()
    queue.append((*shelter_position, 0))

    while queue:
        x, y, distance = queue.popleft()
        if not (0 <= x < width and 0 <= y < height) or distance_field[y][x] <= distance or grid[y][x] == "#":
            continue

        distance_field[y][x] = distance

        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if abs(dx) + abs(dy) != 1:
                    continue
                
                queue.append((x + dx, y + dy, distance + 1))

    return distance_field

def find_tile(grid, char):
    for y, row in enumerate(grid):
        for x, tile in enumerate(row):
            if tile == char:
                return (x, y)

def shortest_path_parallel(grids):
    # Observation: subgrids of a grid have the same dimensions
    width, height = len(grids[0][0]), len(grids[0])
    # Observation: shelter "S" is always in bottom right corner
    # shelter_position = (width - 2, height - 2)
    positions = tuple(find_tile(grids[grid_index], "@") for grid_index in range(len(grids)))
    target_positions = tuple([find_tile(grids[grid_index], "S") for grid_index in range(len(grids))])

    distance_fields = [get_distance_field(grid) for grid in grids]

    visited = set()

    min_instructions_needed = max(distance_fields[grid_index][positions[grid_index][1]][positions[grid_index][0]] for grid_index in range(len(grids)))
    queue = [(min_instructions_needed, positions, 0)]

    while queue:
        priority, positions, instructions = heapq.heappop(queue)
        if positions in visited:
            continue
        visited.add(positions)
        # if any(map(lambda i: grids[i][positions[i][1]][positions[i][0]] == "#", range(len(positions)))):
        #     continue

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_positions = tuple(
                (x + dx, y + dy) if grids[i][y + dy][x + dx] != "#" else (x, y)
                for i, (x, y) in enumerate(positions)
            )

            if new_positions == target_positions:
                return instructions + 1
            
            if new_positions in visited:
                continue

            min_instructions_needed = max(distance_fields[grid_index][new_positions[grid_index][1]][new_positions[grid_index][0]] for grid_index in range(len(grids)))
            heapq.heappush(queue, (instructions + 1 + min_instructions_needed, new_positions, instructions + 1))

    return inf

with open("input.txt") as file:
# with open("demo.txt") as file:
    lines = file.readlines()
    grids = get_grids(lines)

    part_1 = 1
    part_2 = 1

    for grid in grids:
        # print_grid(grid)

        # Observation: each grid contains seperate subgrids which are strictly vertically divided by a column of #
        subgrids = get_subgrids(grid)
        # print_grid(subgrids[2])
        part_1 *= sum(shortest_path(subgrid) for subgrid in subgrids)
        instructions = shortest_path_parallel(subgrids)
        # print(instructions)
        part_2 *= instructions

    print("part 1:", part_1)
    print("part 2:", part_2)