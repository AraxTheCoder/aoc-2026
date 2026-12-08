from collections import defaultdict
from fractions import Fraction

CONSTANT = ""

# with open("demo.txt") as file:
with open("input.txt") as file:
    raw_instructions = file.readlines()
    equations_x = []
    equations_y = []
    for raw_instruction in raw_instructions:
        raw_instruction = raw_instruction.strip()
        coefficients = defaultdict(Fraction)
        x, y = Fraction(0), Fraction(0)

        if " at " in raw_instruction:
            name, _, _, xy = raw_instruction.split(" ")
            x, y = map(Fraction, xy.split(","))
            coefficients[name] += 1
        elif " from " in raw_instruction:
            name, _, xy, _, other = raw_instruction.split(" ")
            x, y = map(Fraction, xy.split(","))
            coefficients[other] -= 1
            coefficients[name] += 1
        elif " between " in raw_instruction:
            name, _, _, first, _, second = raw_instruction.split(" ")
            coefficients[first] -= 1
            coefficients[second] -= 1
            coefficients[name] += 2
        else:
            continue

        equations_x.append({**coefficients, CONSTANT: -x})
        equations_y.append({**coefficients, CONSTANT: -y})

def substitute(form: dict[str, Fraction], name: str, expression: dict[str, Fraction]) -> None:
    factor = form.pop(name)
    for other, weight in expression.items():
        form[other] = form.get(other, 0) + factor * weight
        if form[other] == 0:
            del form[other]

def solve(equations: list[dict[str, Fraction]]) -> dict[str, dict[str, Fraction]]:
    expressions = {}
    for equation in equations:
        for name in [name for name in equation if name in expressions]:
            substitute(equation, name, expressions[name])

        unknowns = [name for name in equation if name != CONSTANT]
        if len(unknowns) == 0:
            continue

        name = unknowns[0]
        factor = equation.pop(name)
        expression = {other: -weight / factor for other, weight in equation.items()}

        for other_expression in expressions.values():
            if name in other_expression:
                substitute(other_expression, name, expression)

        expressions[name] = expression
    
    return expressions

expressions_x = solve(equations_x)
expressions_y = solve(equations_y)

def position_of(name: str) -> tuple[int, int]:
    expression_x, expression_y = expressions_x[name], expressions_y[name]

    return int(expression_x[CONSTANT]), int(expression_y[CONSTANT])

print("part 1:", position_of("SHOVEL"))
print("part 2:", position_of("X"))
