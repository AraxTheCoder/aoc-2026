from functools import partial

def backspace(state: int) -> int:
    return state // 10

def octale(state: int) -> int:
    return int(oct(state)[2:])

def replace(state: int, a: int, b: int) -> int:
    return int(str(state).replace(str(a), str(b)))

def divide(state: int, a: int) -> int:
    return state // a

def multiply(state: int, a: int) -> int:
    return state * a

def append(state: int, a: int) -> int:
    return state * 10 + a

# with open("demo.txt") as file:
with open("input.txt") as file:
    buttons = file.readline().split(" ")
    print(buttons)

    button_functions = []
    for button in buttons:
        if button == "[bksp]":
            button_functions.append(backspace)
        elif button == "[oct]":
            button_functions.append(octale)
        elif "->" in button:
            a, b = map(int, button[1:-1].split("->"))
            button_functions.append(partial(replace, a=a, b=b))
        elif "/" in button:
            a = int(button[2:-1])
            button_functions.append(partial(divide, a=a))
        elif "*" in button:
            a = int(button[2:-1])
            button_functions.append(partial(multiply, a=a))
        else:
            a = int(button[1:-1])
            button_functions.append(partial(append, a=a))
    
    states = {0}
    for clicks in range(3):
        new_states = set()
        for button_function in button_functions:
            for state in states:
                new_states.add(button_function(state))

        states = states.union(new_states)

    print(sorted(states))
    print("part 1:", sum(states))

    states = {0}
    while True:
        new_states = set()
        found_new = False

        for button_function in button_functions:
            for state in states:
                new_state = button_function(state)
                if new_state <= 9999:
                    new_states.add(new_state)
                    if new_state not in states:
                        found_new = True

        if not found_new:
            break
        states = states.union(new_states)

    print("part 2:", sum(states))