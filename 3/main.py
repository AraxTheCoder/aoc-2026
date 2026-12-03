# with open("demo.txt") as file:
with open("input.txt") as file:
    lines = file.readlines()
    width = len(lines[0].strip())
    height = len(lines)

    grid = [list(lines[y].strip()) for y in range(height)]

    # print(grid)
    # print(width, height)

    squares = 0
    for y in range(height):
        for x in range(width):
            # upper left corner
            if grid[y][x] == "#":
                # try all potential lower right corners and check if other corners exist.
                for size in range(1, min(width - x, height - y)):
                    # potential lower right corner
                    if grid[y + size][x + size] == "#":
                        if grid[y][x + size] == "#" and grid[y + size][x] == "#":
                            squares += 1

    print("part 1:" , squares)

    squares = 0
    for y in range(height):
        for x in range(width):
            # upper left corner
            if grid[y][x] == "#":
                # try all potential lower right corners and check if other corners exist.
                for y_other in range(y, height):
                    for x_other in range(x + 1, width):
                        if y == y_other and x == x_other:
                            continue
                        
                        # potential lower right corner
                        if grid[y_other][x_other] == "#":
                            x_middle = (x + x_other) / 2
                            y_middle = (y + y_other) / 2

                            x_half_diag = x - x_middle
                            y_half_diag = y - y_middle

                            x_b = x_middle - y_half_diag
                            y_b = y_middle + x_half_diag
                            if not (0 <= x_b < width and 0 <= y_b < height and x_b.is_integer() and y_b.is_integer()):
                                continue

                            x_d = x_middle + y_half_diag
                            y_d = y_middle - x_half_diag
                            if not (0 <= x_d < width and 0 <= y_d < height and x_d.is_integer() and y_d.is_integer()):
                                continue

                            if grid[int(y_b)][int(x_b)] == "#" and grid[int(y_d)][int(x_d)] == "#":
                                squares += 1

    print("part 2:" , squares)