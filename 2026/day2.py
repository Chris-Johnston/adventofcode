# day 2

def solve(input_str: str):
    color_order = "roygbv"

    current_color = "r"

    distance = 0

    # walk each instruction in the input string
    for instruction in input_str.strip():
        print('instruction', instruction)

        # if the next instruction is the same as the current color, just walk
        # the length of the color order
        if instruction == current_color:
            print('walked around +6')
            distance += len(color_order)
            continue

        # otherwise we are walking to another color
        current_index = color_order.index(current_color)
        next_index = color_order.index(instruction)

        if current_index < next_index:
            delta = next_index - current_index
            print('walked directly to', instruction, 'from', current_color, ' ', distance, '+=', delta)
            # walk directly to the next index without wrapping
            distance += delta
        else:
            # instead, we had to wrap around
            delta = next_index + (len(color_order) - current_index)
            print('walked around to', instruction, 'from', current_color, ' ', distance, '+=', delta)
                        
            distance += delta

        current_color = instruction

    print("distance:", distance)
    return distance

assert solve("obbvb") == 16
assert solve("roygbv") == 11
assert solve("vbgyor") == 30
assert solve("vvvvvv") == 35

REAL_INPUT = """roggyrgyoyvyyrvyrgovrrvrgorgvrrygroyyorvgryggvrygoryoyygovrorvrvgrorgygyrvryoroorryryrgrrorvrrgrgrrvrrvgvggryoyoyvyrvrrroyrrgvorvyrrvgyggroggrrrrgyrgvgvvgvrrvrgryoogrvrrryvvgyrryorrvygrrrrrrryrorrgvoyoyyygvrrrgoyyrrrgygvoogyrvrrrygrgrooovogrryrggrvvrygygvrgrggggryrrrorygvyyrrgrrrgvyyoryvorvrgryrrrryyvrorrggryyyvrrrgovyvoogvgyorroyrvyyyvgyygorryoygrogrrrvgrvgvygovyygrvrrrrvgyyvgooryrrrryyroyorrrooogyyrrgogyvgygvoogrrvoygvvyrgvoororrvgroooovgoogrroggvvroryyyoyoyvyvvyrrvyggvoygyygoygvryyyvgyvrrgyggrryovryvyrrrrrorvrgrggvgyygogyrovrvogrvorgryrrvvgvgrvygrgyrrrvroyvovoggrgvrvrrgryrryrrggggrgvrgvyyogoygrrrygoryrvyrrryorrrrovgvrrryrorvgyygrvvggyvvygyvyyyggrvryyoorrrgvryrrvgrgvgyoryoryrogvrvyorgoggryoryrryyvrggrygvygooryggogyyggygggrrrrrvyrrgrgorgyvoryrrgrorooogrgvyrgyorvvgyoogrorrryrovogoovoogyggrgvgyygvrrvgrooygrggoovvyvrrgorrgorgryrygrrgvryrvrvrrvvrgvyrrorrorvgroorgryrrrrgvgygrrgoyggooryyrgggyoorovrygrrovgrygyoyo"""

solution = solve(REAL_INPUT)

print("answer:", solution)

assert solution == 3397

# part 2

def get_distance(current_color, next_color):
    color_order = "roygbv"

    if current_color == next_color:
        return len(color_order)

    current_index = color_order.index(current_color)
    next_index = color_order.index(next_color)

    if current_index < next_index:
        return next_index - current_index
    else:
        return next_index + (len(color_order) - current_index)


def solve_part2(input_str: str):
    color_order = "roygbv"

    current_color = "r"

    distance = 0

    supplied_instructions = input_str.strip()
    walked_order = ""

    remaining_instructions = list(supplied_instructions)

    while len(remaining_instructions) > 0:
        # get the set of instruction candidates and find the max

        max_distance = 0
        max_instruction = None

        for candidate_instruction in set(remaining_instructions):
            # consider each possible instruction
            # could optimize if the color is the same, don't care right now
            candidate_distance = get_distance(current_color, candidate_instruction)

            if candidate_distance > max_distance:
                max_distance = candidate_distance
                max_instruction = candidate_instruction

        assert max_distance > 0
        assert max_instruction is not None

        print("walking to", max_instruction, "because distance was", max_distance)

        distance += max_distance
        walked_order += max_instruction
        # remove this instruction from the remaining instructions
        remaining_instructions.remove(max_instruction)

        current_color = max_instruction


    # # walk each instruction in the input string
    # for instruction in input_str.strip():
    #     print('instruction', instruction)

    #     # if the next instruction is the same as the current color, just walk
    #     # the length of the color order
    #     if instruction == current_color:
    #         print('walked around +6')
    #         distance += len(color_order)
    #         continue

    #     # otherwise we are walking to another color
    #     current_index = color_order.index(current_color)
    #     next_index = color_order.index(instruction)

    #     if current_index < next_index:
    #         delta = next_index - current_index
    #         print('walked directly to', instruction, 'from', current_color, ' ', distance, '+=', delta)
    #         # walk directly to the next index without wrapping
    #         distance += delta
    #     else:
    #         # instead, we had to wrap around
    #         delta = next_index + (len(color_order) - current_index)
    #         print('walked around to', instruction, 'from', current_color, ' ', distance, '+=', delta)
                        
    #         distance += delta

    #     current_color = instruction

    print("distance:", distance)
    return distance

assert solve_part2("rybryb") == 32
assert solve_part2("vrvbvg") == 33
assert solve_part2("groovyyoyo") == 55
assert solve_part2("roygbvroygbvroygbv") == 103

solution_part2 = solve_part2(REAL_INPUT)

print("answer part2:", solution_part2)

assert solution_part2 == 5515