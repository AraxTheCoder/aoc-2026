from collections import defaultdict
from itertools import chain
from math import sqrt

def print_grid(grid: list[list[int]]):
    for row in grid:
        print(row)

with open("input.txt") as file:
# with open("demo.txt") as file:
    instructions = file.readlines()

    connections = defaultdict(set)
    for instruction in instructions:
        origin, targets = instruction.strip().split("-")
        origin = int(origin)
        targets = list(map(int, targets.split(",")))

        connections[origin] = connections[origin].union(targets)
        for target in targets:
            connections[target].add(origin)

    # print(connections)
    corners = set(map(lambda entry: entry[0], filter(lambda entry: len(entry[1]) == 2, connections.items())))
    sides = set(map(lambda entry: entry[0], filter(lambda entry: len(entry[1]) <= 3, connections.items())))
    # print(corners)
    # print(sides)

    # queue = corners
    # visited = defaultdict(bool)
    # for corner in corners:
    #     visited[corner] = True
    
    # while len(queue) > 1:
    #     id = queue.pop(0)

    #     for target in connections[id]:
    #         if not visited[target]:
    #             visited[target] = True
    #             queue.append(target)

    # print("part 1:", queue[0])

    n = int(sqrt(len(connections)))
    grid = [[0] * n for _ in range(n)]

    origin = corners.pop()
    grid[0][0] = origin
    sides.remove(origin)

    for x in range(1, n):
        id = grid[0][x - 1]
        target = next(filter(lambda id: id in sides, connections[id]))
        sides.remove(target)
        grid[0][x] = target

    for y in range(1, n):
        id = grid[y - 1][0]
        target = next(filter(lambda id: id in sides, connections[id]))
        sides.remove(target)
        grid[y][0] = target

    for y in range(1, n):
        for x in range(1, n):
            targets = connections[grid[y - 1][x]].intersection(connections[grid[y][x - 1]])
            # print(grid[y - 1][x], grid[y][x - 1], targets)
            target = next(filter(lambda id: id != grid[y - 1][x - 1], targets))
            grid[y][x] = target
    
    # print_grid(grid)
    # print("no duplicates:", len(set(chain(*grid))) == n * n)
    print("part 1:", grid[n // 2][n // 2])

    def all_orientations(grid: list[list[int]]) -> list[list[list[int]]]:
        orientations = []
        current = grid
        for _ in range(4):
            orientations.append(current)
            orientations.append([row[::-1] for row in current])
            current = [list(row) for row in zip(*current[::-1])]
        return orientations

    def add(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
        return (p1[0] + p2[0], p1[1] + p2[1])

    def sub(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
        return (p1[0] - p2[0], p1[1] - p2[1])

    # target_pos = [(11, 20), (10, 22), (12, 20)]
    # query_id = 7
    target_pos = [(47, 30), (29,59), (56,35)]
    query_id = 2026
    for orientation in all_orientations(grid):
        real_pos = [(-1, -1)] * 3
        for y in range(n):
            for x in range(n):
                if orientation[y][x] in {1, 2, 3}:
                    real_pos[orientation[y][x] - 1] = (x, y)

        delta = sub(target_pos[0], real_pos[0])
        found_coord = add(real_pos[1], delta) == target_pos[1] and add(real_pos[2], delta) == target_pos[2]

        if found_coord:
            found_query_id = False
            for y in range(n):
                for x in range(n):
                    if orientation[y][x] == query_id:
                        print("part 2:", add(delta, (x, y)))
                        found_query_id = True
                        break
    
                if found_query_id:
                    break
            break