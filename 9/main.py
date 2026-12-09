from collections import defaultdict

def print_grid(grid: list[list]):
    for row in grid:
        print("".join(row))

# with open("demo.txt") as file:
# with open("demo-1.txt") as file:
# with open("demo-2.txt") as file:
# with open("demo-closed.txt") as file:
with open("input.txt") as file:
    grid = [list(line.strip()) for line in file.readlines()]
    height, width = len(grid), len(grid[0])
    # print_grid(grid)

    def access(x, y):
        if not (0 <= x < width and 0 <= y < height):
            return "#"

        return grid[y][x]

    def possible_connections(x, y):
        possible_connections = 0

        if access(x - 1, y) in {".", "L", "F", "-"}:
            possible_connections += 1
        if access(x + 1, y) in {".", "J", "7", "-"}:
            possible_connections += 1
        if access(x, y - 1) in {".", "7", "F", "|"}:
            possible_connections += 1
        if access(x, y + 1) in {".", "L", "J", "|"}:
            possible_connections += 1

        return possible_connections

    def deduced_placements(x, y):
        if access(x, y) != ".":
            return False

        indirect_contrained = possible_connections(x, y) == 2
        c = "." if indirect_contrained else ""

        fixed = True
        if access(x - 1, y) in {"F", "L", "-", c} and access(x + 1, y) in {"J", "7", "-", c}:
            grid[y][x] = "-"
        elif access(x, y - 1) in {"F", "7", "|", c} and access(x, y + 1) in {"J", "L", "|", c}:
            grid[y][x] = "|"
        elif access(x, y - 1) in {"F", "7", "|", c} and access(x - 1, y) in {"F", "L", "-", c}:
            grid[y][x] = "J"
        elif access(x, y + 1) in {"J", "L", "|", c} and access(x + 1, y) in {"J", "7", "-", c}:
            grid[y][x] = "F"
        elif access(x, y + 1) in {"J", "L", "|", c} and access(x - 1, y) in {"F", "L", "-", c}:
            grid[y][x] = "7"
        elif access(x, y - 1) in {"F", "7", "|", c} and access(x + 1, y) in {"J", "7", "-", c}:
            grid[y][x] = "L"
        else:
            fixed = False

        if not fixed:
            return False
        
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if abs(dy) + abs(dx) != 1:
                    continue

                deduced_placements(x + dx, y + dy)

        return True

    obstacles = 0
    for y in range(height):
        for x in range(width):
            if grid[y][x] == "#":
                obstacles += 1
                continue

            deduced_placements(x, y)
    
    print_grid(grid)

    base_time = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    def print_time(grid) -> int:
        print_time = 0

        for y in range(height):
            for x in range(width):
                if grid[y][x] in {".", "#"}:
                    continue

                position_factor = 1 + y + x * 1000
                print_time += base_time[grid[y][x]] * position_factor
        
        return print_time
    
    print("part 1:", print_time(grid))
