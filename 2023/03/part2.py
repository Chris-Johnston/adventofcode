example_input = """
467..114..
...*......
..35..633.
......#...
617*......
.....+.58.
..592.....
......755.
...$.*....
.664.598..""".strip()

def parse_map(input: str):
    lines = input.splitlines()

    found_symbols = {}

    x_dimension = len(lines[0])
    y_dimension = len(lines)
    print('dimensions:', x_dimension, y_dimension)
    m = []

    y = 0
    for line in input.splitlines():
        # m.append(list(*line.strip()))
        # l = [c for c in line]
        # m.append(l)
        x = 0
        l = []
        for c in line:
            l.append(c)

            if c != '.' and c not in '0123456789':
                found_symbols[(x, y)] = c
            x += 1

        m.append(l)
        y += 1
    print(m)

    print('found symbols at', found_symbols)
    return m, found_symbols

def find_numbers(m):
    # finds spans of numbers, and tracks their indexes
    # and stores them in a separate list,
    # so that we don't match the same number once (in case of duplicates)
    number_index = []
    found_numbers = {}
    current_index = 0

    for y in range(len(m)):
        # assuming that all numbers are left to right
        current_number = None

        for x in range(len(m[y])):
            if m[y][x] in '0123456789':
                digit = int(m[y][x])

                found_numbers[(x, y)] = current_index

                if current_number is not None:
                    current_number *= 10
                    current_number += digit
                else:
                    current_number = digit
            else:
                # end of digit
                if current_number is not None:
                    number_index.append(current_number) 
                    # number_index[current_index] = current_number
                    current_number = None
                    current_index += 1
        
        if current_number is not None:
            number_index.append(current_number)
            # number_index[current_index] = current_number
            current_number = 0
            current_index += 1

    print('found the numbers', number_index)
    print('at numbers', found_numbers)

    return found_numbers, number_index

def walk_symbols(m, found_symbols, found_numbers, number_index):
    matched_indexes = set()
    delta_coordinates = [
        (-1, 0),
        (-1, -1),
        (-1, 1),
        (1, 0),
        (1, 1),
        (1, -1),
        (0, -1),
        (0, 1)
    ]

    x_dimension = len(m[0])
    y_dimension = len(m)

    sum = 0

    for sx, sy in found_symbols:
        print('walking symbol', (sx, sy), found_symbols[(sx, sy)])

        symbol = found_symbols[(sx, sy)]
        if symbol != '*':
            print('ignoring non gear')
            continue

        adjacent_indexes = set()

        for dx, dy in delta_coordinates:
            x = sx + dx
            y = sy + dy
            # print('checking coord', (x, y))
            if x < 0 or x >= x_dimension or y < 0 or y >= y_dimension:
                # out of bounds
                # print('\twas out of bounds')
                continue
            if (x, y) in found_numbers:
                found_index = found_numbers[(x, y)]
                print('\tfound', (x, y), 'which was index', found_index)
                adjacent_indexes.add(found_index)
        
        if len(adjacent_indexes) == 1:
            # ignore
            continue

        a = 1
        for adj in adjacent_indexes:
            match = number_index[adj]
            print('matched', match)
            a *= match
        
        print('adding', a, 'to sum')
        sum += a

    # for idx in matched_indexes:
    #     match = number_index[idx]
    #     print('matched number', match)
    #     sum += match

    print('answer', sum)
    return sum

def solve(input):
    m, found_symbols = parse_map(input)
    found_numbers, number_index = find_numbers(m)
    print('found numbers', found_numbers)
    return walk_symbols(m, found_symbols, found_numbers, number_index)

assert solve(example_input) == 467835

with open('input.txt', 'rt') as input:
    solve(input.read())