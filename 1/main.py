from collections import Counter
from functools import reduce

with open("input.txt") as file:
# with open("demo.txt") as file:
    data = map(int, file.readlines())
    counter = Counter(data)

    most_common = counter.most_common(3)
    result = 1
    for id, count in most_common:
        result *= id

    print("part 1:", result)

    least_common = counter.most_common()[-3:]
    result = 1
    for id, count in least_common:
        result *= id

    print("part 2:", result)