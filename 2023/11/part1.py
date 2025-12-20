example_input = """
...#......
.......#..
#.........
..........
......#...
.#........
.........#
..........
.......#..
#...#.....
""".strip()

def parse_map(input: str):

    map_points = []
    max_x = 0
    y = 0
    for line in input.splitlines():
        x = 0
        for c in line.strip():
            if c == '#':
                map_points.append((x, y))
            x += 1
        max_x = x
        y += 1

    bounds = (max_x, y)

    return map_points, bounds

def expand_rows(map_points, bounds):
    # scan each row to see which are completely empty
    empty_rows = []
    # then for each row which is empty, add one to the y coordinate
    # for each empty row less than the current y

    for y in range(bounds[1]):
        # row

        is_empty = True
        for x in range(bounds[0]):
            if (x, y) in map_points:
                is_empty = False
                break

        if is_empty:
            empty_rows.append(y)

    new_points = []
    for x, y in map_points:
        # count rows less than y
        count_less_than = len([row for row in empty_rows if y > row])
        print('count less than', count_less_than)

        new_points.append((x, y + count_less_than))
    
    new_bounds = (bounds[0], bounds[1] + len(new_points))
    return new_points, new_bounds

    
def expand_cols(map_points, bounds):
    # scan each row to see which are completely empty
    empty_cols = []
    # then for each row which is empty, add one to the y coordinate
    # for each empty row less than the current y

    for x in range(bounds[0]):
        # row

        is_empty = True
        for y in range(bounds[1]):
            if (x, y) in map_points:
                is_empty = False
                break

        if is_empty:
            empty_cols.append(y)

    new_points = []
    for x, y in map_points:
        # count rows less than y
        count_less_than = len([col for col in empty_cols if x > col])

        new_points.append((x + count_less_than, y))
    
    new_bounds = (bounds[0] + len(new_points), bounds[1])
    return new_points, new_bounds

def print_map(map, bounds):
    # show
    print('-----')
    for y in range(bounds[1]):
        print()
        for x in range(bounds[0]):
            point = (x, y)
            if point in map:
                print("#", end='')
            else:
                print(".", end='')
    print('\n----')

def solve(input: str):

    map, bounds = parse_map(input)
    print_map(map, bounds)
    map, bounds = expand_rows(map, bounds)
    print_map(map, bounds)
    map, bounds = expand_cols(map, bounds)
    print_map(map, bounds)

    return -1

assert solve(example_input) == 1337