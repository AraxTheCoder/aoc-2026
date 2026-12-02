from collections import Counter

with open("input.txt") as file:
    program = file.readline()

# program = "roygbvroygbvroygbv"
order = "roygbv"
order_map = dict((color, index) for index, color in enumerate(order))

def distance_for_prog(program: str) -> int:
    current_color = 0
    distance_traveled = 0
    for step in program:
        step_color = order_map[step]
        distance_to_step = ((len(order) + step_color) - current_color) % len(order)
        if distance_to_step == 0:
            distance_to_step = 6

        # print(order[current_color], step, distance_to_step)

        distance_traveled += distance_to_step
        current_color = step_color

    return distance_traveled

print("part 1:", distance_for_prog(program))

counter = Counter(program)
rearrange_order = "rvbgyo"
rearranged = ""

for order_color in rearrange_order:
    rearranged += order_color * counter[order_color]

print("part 2:" , distance_for_prog(rearranged))