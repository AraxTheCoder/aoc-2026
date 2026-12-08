from math import sqrt, ceil

# with open("demo.txt") as file:
with open("input.txt") as file:
    lines = file.readlines()
    seed = lines[0].strip().split(": ")[-1]
    start = int(lines[1].strip().split(": ")[-1])
    length = int(lines[2].strip().split(": ")[-1])
    # print(seed, start, length)

    def find_pass(seed, start, length):
        # prev = list(seed)
        # n = 1
        # while len(prev) < start + length:
        #     prev.extend(reversed(prev[(n-1):(n-1)+n]))
        #     # print(n, prev)
        #     n += 1

        # return "".join(prev[(start-1):(start-1)+length])
        seed_len = len(seed)

        indices = list(range(start, start+length))
        steps = [ceil(sqrt(2 * (i - seed_len)) - 0.5) for i in indices]
        # print("indices:", indices)
        # print("steps:", steps)

        while sum(steps) != 0:
            for i in range(len(indices)):
                if steps[i] == 0:
                    continue
                max_for_step = int((steps[i] * (steps[i] + 1)) / 2 + seed_len)
                offset = max_for_step - indices[i]
                indices[i] = steps[i] + offset
                steps[i] = ceil(sqrt(max(2 * (indices[i] - seed_len), 0)) - 0.5)

            # print("indices:", indices)
            # print("steps:", steps)

        return "".join(map(lambda i: seed[i - 1], indices))

    # print("test:" , find_pass(seed, 12, 4))
    # print("test:" , find_pass(seed, 11, 4))
    print("part 1:" , find_pass(seed, start, length))
    print("part 2:" , find_pass(seed, 100000000000000 + start, length))