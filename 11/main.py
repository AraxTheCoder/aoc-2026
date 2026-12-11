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

def run_reverse(raw_instructions):
    accs = {2026}
    count = len(raw_instructions)
    for i, raw_instruction in enumerate(reversed(raw_instructions)):
        raw_instruction_parts = raw_instruction.strip().split(" ")

        if len(raw_instruction_parts) == 5:
            target, _, val1, op, val2 = raw_instruction_parts

            new_accs = set()
            for resulting_acc in accs:    
                if op == "-":
                    # resulting_acc = x - old_acc <=> old_acc = x - resulting_acc
                    x = int(val1)
                    old_acc = x - resulting_acc
                else:
                    # resulting_acc = old_acc + x <=> old_acc = resulting_acc - x
                    x = int(val2)
                    old_acc = resulting_acc - x

                new_accs.add(old_acc)
            
            accs = new_accs
        
        if len(raw_instruction_parts) == 9:
            target, _, val1, op, val2, _, _, comp, y = raw_instruction_parts

            new_accs = set()
            for resulting_acc in accs:
                y = int(y)

                # print(val1, val2, op)
                if op == "-":
                    # resulting_acc = x - old_acc <=> old_acc = x - resulting_acc
                    x = int(val1)
                    old_acc = x - resulting_acc
                else:
                    # resulting_acc = old_acc + x <=> old_acc = resulting_acc - x
                    x = int(val2)
                    old_acc = resulting_acc - x

                if INVERSE_CONDITIONS[comp](resulting_acc, y):
                    new_accs.add(resulting_acc)

                # print(new_acc, comp, y)
                if CONDITIONS[comp](old_acc, y):
                    new_accs.add(old_acc)
            
            accs = new_accs
        print(f"{i+1}/{count} {len(accs)}")
        # print(accs)

    return accs

with open("demo.txt") as file:
# with open("input.txt") as file:
    raw_instructions = file.readlines()

    run(raw_instructions)
    print("part 1:", registers["acc"])

    # raw_instructions = [
    #     "acc = 4765 - acc if acc < 2382",
    #     "acc = acc + -1 if acc < 2384",
    #     "acc = 4769 - acc if acc < 2385",
    #     "acc = acc + -359",
    # ]
    location_ids = run_reverse(raw_instructions)
    print("part 2:", len(location_ids))