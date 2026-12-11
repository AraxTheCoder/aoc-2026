registers = {
    "acc": 2026
}

def try_int_or_fill(value):
    if value in registers:
        return registers[value]

    return int(value)

CONDITIONS = {
    "<": lambda a, b: a < b,
    ">": lambda a, b: a > b,
}

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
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

# with open("demo.txt") as file:
with open("input.txt") as file:
    raw_instructions = file.readlines()

    run(raw_instructions)
    print("part 1:", registers["acc"])

    # registers["acc"] = 2026
    # raw_instructions = [
    #     "acc = acc + -359",
    #     # "acc = 4769 - acc if acc < 2385"
    # ]
    # run(raw_instructions)
    # print("part 1:", registers["acc"])