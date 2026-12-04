# with open("test.txt") as file:
# with open("demo.txt") as file:
with open("input.txt") as file:
    codes = file.readlines()

    def find_generator_length_sum(codes) -> int:
        sum_generator_length = 0
        for code in codes:
            code = list(code.strip())
    
            for length in range(1, len(code) + 1):
                generator = code[:length]
                generates = True
    
                for i in range(length, len(code)):
                    if code[i] != generator[i % length]:
                        if code[i] == "?":
                            continue
    
                        if generator[i % length] == "?":
                            generator[i % length] = code[i]
                            continue
    
                        generates = False
                        break
    
                if generates:
                    sum_generator_length += len(generator)
                    # print(generator)
                    break

        return sum_generator_length
    
    print("part 1:", find_generator_length_sum(codes))
    print("part 2:", find_generator_length_sum(["".join(codes).replace("\n", "")]))