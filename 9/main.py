TILES = {"|": "NS", "-": "WE", "F": "SE", "7": "WS", "L": "NE", "J": "NW"}
DIR_TO_TILE = dict(("".join(sorted(direction)), name) for name, direction in TILES.items())
STEP = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
OPPOSITE = {"N": "S", "S": "N", "W": "E", "E": "W"}
BASE_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def print_grid(options):
    for row in options:
        line = []
        for direction_options in row:
            content = ""
            if len(direction_options) == 0:
                content = "#"
            elif len(direction_options) == 2:
                content = DIR_TO_TILE["".join(sorted(direction_options))]
            else:
                content = "."

            line.append(content)

        print("".join(line))

def print_options(options):
    for row in options:
        print(" ".join(["".join(direction_options).ljust(4) for direction_options in row]))

def print_time(options) -> int:
    print_time = 0

    for y in range(len(options)):
        for x in range(len(options[0])):
            if len(options[y][x]) != 2:
                continue

            position_factor = 1 + y + x * 1000
            print_time += BASE_TIME[DIR_TO_TILE["".join(sorted(options[y][x]))]] * position_factor
    
    return print_time

def solve(grid, closed_loop: bool):
    height, width = len(grid), len(grid[0])
    options = [[set() if grid[y][x] == "#" else set(STEP) for x in range(width)] for y in range(height)]
    forced = [[set() for _ in range(width)] for _ in range(height)]
    path_ends = {}
    path_lengths = {}
    target_path_length = sum(c != "#" for row in grid for c in row)

    for y in range(height):
        for x in range(width):
            if grid[y][x] == ".":
                options[y][x] = set("NSWE")
            elif grid[y][x] == "#":
                options[y][x] = set()
            else:
                options[y][x] = set("NSWE")

    def get_options(x: int, y: int) -> tuple[set[str]]:
        if not (0 <= x < width and 0 <= y < height):
            return set()

        return options[y][x]

    def remove_direction_option(x, y, direction):
        if direction not in get_options(x, y):
            return
        
        options[y][x].discard(direction)
        dx, dy = STEP[direction]
        remove_direction_option(x + dx, y + dy, OPPOSITE[direction])
        check_if_fixed(x, y)

    def check_if_fixed(x, y):
        if len(forced[y][x]) == 2:
            for direction in options[y][x] - forced[y][x]:
                remove_direction_option(x, y, direction)

        if len(options[y][x]) == 2:
            for direction in options[y][x] - forced[y][x]:
                force_direction(x, y, direction)

    def force_direction(x, y, direction):
        if direction in forced[y][x]:
            return

        dx, dy = STEP[direction]
        forced[y][x].add(direction)
        forced[y + dy][x + dx].add(OPPOSITE[direction])

        if closed_loop:
            path_end_this = path_ends.get((x, y), (x, y))
            path_end_other = path_ends.get((x + dx, y + dy), (x + dx, y + dy))

            if path_end_this != path_end_other:
                path_length = path_lengths.get(path_end_this, 1) + path_lengths.get(path_end_other, 1)
                path_ends[path_end_this] = path_end_other
                path_ends[path_end_other] = path_end_this
                path_lengths[path_end_this] = path_length
                path_lengths[path_end_other] = path_length

                if path_length < target_path_length:
                    for direction, (ddx, ddy) in STEP.items():
                        if (path_end_this[0] + ddx, path_end_this[1] + ddy) == path_end_other and direction not in forced[path_end_this[1]][path_end_this[0]]:
                            remove_direction_option(*path_end_this, direction)

        check_if_fixed(x, y)
        check_if_fixed(x + dx, y + dy)

    for y in range(height):
        for x in range(width):
            # Removes directions that would "leave" the field
            for direction, (dx, dy) in STEP.items():
                if not get_options(x + dx, y + dy):
                    remove_direction_option(x, y, direction)

            # Forces the directions of the given input
            for direction in TILES.get(grid[y][x], ""):
                force_direction(x, y, direction)
    
    # print_options(options)
    # print_grid(options)
    return print_time(options)

# with open("demo.txt") as file:
# with open("demo-1.txt") as file:
# with open("demo-2.txt") as file:
# with open("demo-closed.txt") as file:
with open("input.txt") as file:
    grid = [list(line.strip()) for line in file.readlines()]
    print("part 1:", solve(grid, False))
    print("part 2:", solve(grid, True))