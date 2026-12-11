registers = {
    "acc": 2026
}

def try_int_or_fill(value):
    if value in registers:
        return registers[value]

    return int(value)

def try_int_or_acc(value, acc):
    if value == "acc":
        return acc

    return int(value)

CONDITIONS = {
    "<": lambda a, b: a < b,
    ">": lambda a, b: a > b,
}

INVERSE_CONDITIONS = {
    "<": lambda a, b: a >= b,
    ">": lambda a, b: a <= b,
}

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
}

INVERSE_OPERATIONS = {
    "+": lambda a, b: a - b,
    "-": lambda a, b: a + b,
}

INVERSE_COMPARISON = {
    "<": ">=",
    ">": "<=",
}

def run(raw_instructions) -> int:
    for raw_instruction in raw_instructions:
        raw_instruction_parts = raw_instruction.strip().split(" ")

        if len(raw_instruction_parts) == 5:
            target, _, val1, op, val2 = raw_instruction_parts
            val1 = try_int_or_fill(val1)
            val2 = try_int_or_fill(val2)

            registers[target] = OPERATIONS[op](val1, val2)

        if len(raw_instruction_parts) == 9:
            target, _, val1, op, val2, _, con1, comp, con2 = raw_instruction_parts
            val1 = try_int_or_fill(val1)
            val2 = try_int_or_fill(val2)
            con1 = try_int_or_fill(con1)
            con2 = try_int_or_fill(con2)

            if CONDITIONS[comp](con1, con2):
                registers[target] = OPERATIONS[op](val1, val2)
    
    return registers["acc"]

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if len(intervals) == 0:
        return []

    intervals.sort(key = lambda interval: interval[0])
    merged_intervals = [intervals[0]]

    for start, end in intervals[1:]:
        last_start, last_end = merged_intervals[-1]

        if start <= last_end + 1:
            merged_intervals[-1] = (last_start, max(end, last_end))
        else:
            merged_intervals.append((start, end))

    return merged_intervals

def invert_operation(resulting_acc_interval, op, val1, val2):
    start, end = resulting_acc_interval
    if op == "-":
        # resulting_acc_interval = x - input_acc_interval <=> input_acc_interval = x - resulting_acc_interval
        x = int(val1)
        input_acc_interval = (x - end, x - start)
    else:
        # resulting_acc_interval = input_acc_interval + x <=> input_acc_interval = resulting_acc_interval - x
        x = int(val2)
        input_acc_interval = (start - x, end - x)

    return input_acc_interval

def adjust_interval(interval, comp, y):
    a, b = interval

    if comp == "<":
        b = min(b, y - 1)
    elif comp == "<=":
        b = min(b, y)
    elif comp == ">":
        a = max(a, y + 1)
    elif comp == ">=":
        a = max(a, y)
    
    return (a, b) if a <= b else None

def run_reverse(raw_instructions):
    acc_intervals = [(2026, 2026)]

    instruction_count = len(raw_instructions)
    for i, raw_instruction in enumerate(reversed(raw_instructions)):
        raw_instruction_parts = raw_instruction.strip().split(" ")

        if len(raw_instruction_parts) == 5:
            target, _, val1, op, val2 = raw_instruction_parts

            input_acc_intervals = []
            for resulting_acc_interval in acc_intervals:
                input_acc_interval = invert_operation(resulting_acc_interval, op, val1, val2)

                input_acc_intervals.append(input_acc_interval)
            
            acc_intervals = input_acc_intervals
        
        if len(raw_instruction_parts) == 9:
            target, _, val1, op, val2, _, _, comp, y = raw_instruction_parts

            input_acc_intervals = []
            for resulting_acc_interval in acc_intervals:
                y = int(y)

                # print(val1, val2, op)
                input_acc_interval = invert_operation(resulting_acc_interval, op, val1, val2)
                input_acc_interval_adjusted = adjust_interval(input_acc_interval, comp, y)
                if input_acc_interval_adjusted != None:
                    input_acc_intervals.append(input_acc_interval_adjusted)

                resulting_acc_interval_adjusted = adjust_interval(resulting_acc_interval, INVERSE_COMPARISON[comp], y)
                if resulting_acc_interval_adjusted != None:
                    input_acc_intervals.append(resulting_acc_interval_adjusted)
            
            acc_intervals = input_acc_intervals

        acc_intervals = merge_intervals(acc_intervals)
        # print(acc_intervals)
        print(f"{i+1}/{instruction_count} {len(acc_intervals)}")
        # print(accs)

    return acc_intervals

# with open("demo.txt") as file:
with open("input.txt") as file:
    raw_instructions = file.readlines()

    run(raw_instructions)
    print("part 1:", registers["acc"])

    # print(merge_intervals([(0, 1), (1, 2), (10, 17), (3, 7)]))

    # raw_instructions = [
    #     # "acc = 4765 - acc if acc < 2382",
    #     # "acc = acc + -1 if acc < 2384",
    #     "acc = 4769 - acc if acc < 2385",
    #     "acc = acc + -359",
    # ]
    location_id_intervals = run_reverse(raw_instructions)
    location_ids_amount = sum(end - start + 1 for start, end in location_id_intervals)
    print("part 2:", location_ids_amount)