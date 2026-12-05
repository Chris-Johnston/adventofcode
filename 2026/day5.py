# day 5

import itertools

# each instruction is going to be a word and the inputs if any
INSTRUCTION_APPEND = "append" # [A]
INSTRUCTION_MULT = "mult" # [*A]
INSTRUCTION_DIV = "div" # [/A]
INSTRUCTION_REPLACE = "replace" # [A->B]
INSTRUCTION_OCT = "oct" # [oct]
INSTRUCTION_BKSP = "bksp" # [bksp]

def parse_instruction(instruction):
    print("instruction", instruction)

    if instruction == "[bksp]":
        return (INSTRUCTION_BKSP, None)
    elif instruction == "[oct]":
        return (INSTRUCTION_OCT, None)

    # maybe should have used regex

    instruction = instruction.replace("[", "").replace("]", "")

    if instruction[0] == "*":
        return (INSTRUCTION_MULT, int(instruction[1:]))

    if instruction[0] == "/":
        return (INSTRUCTION_DIV, int(instruction[1:]))

    if "->" in instruction:
        A, B = instruction.split("->")
        return (INSTRUCTION_REPLACE, (int(A), int(B)))

    return (INSTRUCTION_APPEND, int(instruction))

def evaluate(starting_number, instructions):
    number = starting_number

    for instruction in instructions:

        print(f"{number} -> {instruction} = ", end="")
        if instruction[0] == INSTRUCTION_APPEND:
            number *= 10
            number += instruction[1]
            print(f"{number}")
            continue

        if instruction[0] == INSTRUCTION_BKSP:
            number //= 10
            print(f"{number}")
            continue

        if instruction[0] == INSTRUCTION_DIV:
            number //= instruction[1]
            print(f"{number}")
            continue

        if instruction[0] == INSTRUCTION_MULT:
            number *= instruction[1]
            print(f"{number}")
            continue

        if instruction[0] == INSTRUCTION_OCT:
            # cast to oct, trim off prefix, convert to base 10
            number = int(str(oct(number)).replace("0o", ""))
            print(f"{number}")
            continue

        if instruction[0] == INSTRUCTION_REPLACE:
            number_str = str(number)
            number_str = number_str.replace(str(instruction[1][0]), str(instruction[1][1]))
            number = int(number_str)
            print(f"{number}")
            continue

    return number

# 36: [9][/2][*9]

assert evaluate(0, [(INSTRUCTION_APPEND, 9), (INSTRUCTION_DIV, 2), (INSTRUCTION_MULT, 9)]) == 36

assert evaluate(0, [(INSTRUCTION_APPEND, 9), (INSTRUCTION_MULT, 9), (INSTRUCTION_APPEND, 9)]) == 819

assert evaluate(0, [(INSTRUCTION_APPEND, 9), (INSTRUCTION_APPEND, 9), (INSTRUCTION_MULT, 9)]) == 891
    
def solve(input_str: str):
    input_str = input_str.strip()

    # parse out all of the available instructions
    instructions = []

    for instruction in input_str.split():
        instructions.append(parse_instruction(instruction))

    # get all combinations of these three instructions with replacement
    found_numbers = {
        0: [] # no-op
    }

    for iter_length in range(1, 4):
        print('testing iter length', iter_length)
        # this wasn't working because it wasn't getting all of the unique orderings
        # for iter in itertools.combinations_with_replacement(instructions, iter_length):
        for iter in itertools.product(instructions, repeat=iter_length):
            # print("testing iteration:", iter)

            found_number = evaluate(0, iter)

            if found_number in found_numbers:
                # check if the current iteration is a shorter path
                if len(iter) < len(found_numbers[found_number]):
                    found_numbers[found_number] = iter
                # otherwise this is a long iteration and we didn't need to do the work
                # oh well
            else:
                print('found a new number', found_number, 'in', iter)
                found_numbers[found_number] = iter

    # then for all of the found numbers get the sum of all of the keys
    # but also print them out for debugging

    sum_numbers = 0

    for number in sorted(found_numbers.keys()):
        sum_numbers += number
        print(f"{number}: {found_numbers[number]}")

    return sum_numbers

EXAMPLE_INPUT = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
EXAMPLE_SOLUTION = 4268

# example solution
example_solution = solve(EXAMPLE_INPUT)
print("example solution", example_solution)

assert example_solution == EXAMPLE_SOLUTION

REAL_INPUT = """[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"""

solution = solve(REAL_INPUT)

print("answer:", solution)

# assert solution != wronganswer
assert solution == 27045

# part 2

EXAMPLE_SOLUTION_PART2 = 35332647

def evaluate_part2(starting_number, instructions):
    number = starting_number

    for instruction in instructions:

        next_number = number

        # print(f"{number} -> {instruction} = ", end="")
        if instruction[0] == INSTRUCTION_APPEND:
            next_number *= 10
            next_number += instruction[1]
            # print(f"{next_number}")

        if instruction[0] == INSTRUCTION_BKSP:
            next_number //= 10
            # print(f"{next_number}")

        if instruction[0] == INSTRUCTION_DIV:
            next_number //= instruction[1]
            # print(f"{next_number}")

        if instruction[0] == INSTRUCTION_MULT:
            next_number *= instruction[1]
            # print(f"{next_number}")

        if instruction[0] == INSTRUCTION_OCT:
            # cast to oct, trim off prefix, convert to base 10
            next_number = int(str(oct(next_number)).replace("0o", ""))
            # print(f"{next_number}")

        if instruction[0] == INSTRUCTION_REPLACE:
            number_str = str(next_number)
            number_str = number_str.replace(str(instruction[1][0]), str(instruction[1][1]))
            next_number = int(number_str)
            # print(f"{next_number}")

        if next_number > 9999:
            # this is a no-op
            pass
        else:
            number = next_number

    return number

def solve_part2(input_str: str):
    input_str = input_str.strip()

    # parse out all of the available instructions
    instructions = []

    for instruction in input_str.split():
        instructions.append(parse_instruction(instruction))

    # get all combinations of these three instructions with replacement
    found_numbers = {
        0: [] # no-op
    }

    # for iter_length in range(1, 9999):

    #     # not really sure what the exit condition is, so going to keep going
    #     # until we hit an iteration where no new numbers were found
    #     found_a_number_this_iter = False

        
    #     print('testing iter length', iter_length)

    #     # for part 2 I suspect that I will not be able to continue doing this
    #     # but instead will have to start looping over existing saved numbers, using their number as a starting point
    #     for iter in itertools.product(instructions, repeat=iter_length):
    #         # print("testing iteration:", iter)

    #         found_number = evaluate_part2(0, iter)

    #         if found_number in found_numbers:
    #             # check if the current iteration is a shorter path
    #             if len(iter) < len(found_numbers[found_number]):
    #                 found_numbers[found_number] = iter
    #             # otherwise this is a long iteration and we didn't need to do the work
    #             # oh well
    #         else:
    #             print('found a new number', found_number, 'in', iter)
    #             found_numbers[found_number] = iter
    #             found_a_number_this_iter = True

    #     if found_a_number_this_iter == False:
    #         # stop increasing size if we cannot find a new number
    #         break

    found_a_number_this_iter = True

    while found_a_number_this_iter == True:
    
            # not really sure what the exit condition is, so going to keep going
            # until we hit an iteration where no new numbers were found
            found_a_number_this_iter = False
    
            # for part 2 I suspect that I will not be able to continue doing this
            # but instead will have to start looping over existing saved numbers, using their number as a starting point
            # for iter in itertools.product(instructions, repeat=iter_length):

            # snap the found numbers per iteration
            found_numbers_start_iter = list(found_numbers.keys())

            # try all of the instructions out against all of the known numbers
            for known_number in found_numbers_start_iter:
                for instruction in instructions:
                    # print("testing iteration:", iter)
        
                    found_number = evaluate_part2(known_number, [(instruction)])
        
                    if found_number in found_numbers:
                        # no longer conerned about tracking shortest path
                        pass

                        # check if the current iteration is a shorter path
                        # if len(iter) < len(found_numbers[found_number]):
                        #     found_numbers[found_number] = iter
                        # otherwise this is a long iteration and we didn't need to do the work
                        # oh well
                    else:
                        print('found a new number', found_number)
                        found_numbers[found_number] = []
                        found_a_number_this_iter = True

    # then for all of the found numbers get the sum of all of the keys
    # but also print them out for debugging

    sum_numbers = 0

    for number in sorted(found_numbers.keys()):
        sum_numbers += number
        # print(f"{number}: {found_numbers[number]}")

    return sum_numbers

example_solution_part2 = solve_part2(EXAMPLE_INPUT)
print("example solution part2", example_solution_part2)

assert example_solution_part2 == EXAMPLE_SOLUTION_PART2

solution_part2 = solve_part2(REAL_INPUT)

print("answer part2:", solution_part2)

# assert solution_part2 != wronganswer
assert solution_part2 == 40365486