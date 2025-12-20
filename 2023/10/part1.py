example_input = """
.....
.S-7.
.|.|.
.L-J.
.....
""".strip()

example2 = """
..F7.
.FJ|.
SJ.L7
|F--J
LJ...""".strip()

valid_coords = set('|-LJ7FS')

def parse_map(input: str):
    map = {}
    starting_coord = None

    y = 0
    for line in input.splitlines():
        if len(line.strip()) == 0:
            print('blank line')
            continue

        y += 1
        x = 0
        for c in line.strip():
            x += 1

            if c == 'S':
                starting_coord = (x, y)
            
            if c != '.' and c in valid_coords:
                map[(x, y)] = c

    return map, starting_coord

def is_connected(coord, delta, map, allowed: str):
    x = coord[0] + delta[0]
    y = coord[1] + delta[1]
    if (x, y) in map:
        c = map[(x, y)]
        if c in allowed:
            return True
    return False

def get_adjacent(coord, map):
    # first get possible neighboring coords, and then filter to those
    # which aren't in the map
    neighboring_deltas = []

    NORTH = (0, -1)
    SOUTH = (0, 1)
    EAST = (1, 0)
    WEST = (-1, 0)

    current_pos = map[coord]

    if current_pos == 'S':
        # this wrong, need to check if these are connected
        neighboring_deltas = [
            # NORTH,
            # SOUTH,
            # EAST,
            # WEST
        ]
        if is_connected(coord, NORTH, map, '|7F'):
            neighboring_deltas.append(NORTH)
        if is_connected(coord, SOUTH, map, '|LJ'):
            neighboring_deltas.append(SOUTH)
        if is_connected(coord, EAST, map, '-J7'):
            neighboring_deltas.append(EAST)
        if is_connected(coord, WEST, map, '-LF'):
            neighboring_deltas.append(WEST)

        print('starting is connected to', neighboring_deltas)

    elif current_pos == '|':
        neighboring_deltas = [
            NORTH, SOUTH
        ]
    elif current_pos == '-':
        neighboring_deltas = [
            EAST, WEST
        ]
    elif current_pos == 'L':
        neighboring_deltas = [
            NORTH, EAST
        ]
    elif current_pos == 'J':
        neighboring_deltas = [
            NORTH, WEST
        ]
    elif current_pos == '7':
        neighboring_deltas = [
            SOUTH, WEST
        ]
    elif current_pos == 'F':
        neighboring_deltas = [
            SOUTH, EAST
        ]
    else:
        # haven't hit this...
        assert f"what the heck is a {current_pos}"

    # bounds check
    neighboring_coords = []

    for dx, dy in neighboring_deltas:
        new_x = coord[0] + dx
        new_y = coord[1] + dy

        # bounds check doesn't matter toooo much given that we check against the map anyways
        # if new_x < 1 or new_y < 1:
        #     continue

        # check each is in the map, and so they are not empty space
        neighbor_coord = (new_x, new_y)
        if neighbor_coord in map:
            neighboring_coords.append(neighbor_coord)

    return neighboring_coords


def solve(input: str):
    map, starting_coord = parse_map(input)

    # each time we encounter a branch, add candidates that
    # have not been visited to this list
    current_depth = set()
    current_depth.add(starting_coord)
    current_depth_count = 0

    # track all visited so far and their depth
    depths = {
        starting_coord: 0,
    }

    while True:
        current_depth_count += 1
        visited_this_round = set()

        for coord in current_depth:
            neighboring = get_adjacent(coord, map)

            for neighbor in neighboring:
                if neighbor not in depths:
                    depths[neighbor] = current_depth_count
                    visited_this_round.add(neighbor)

        # print("step", current_depth_count, "visited", visited_this_round)
        if len(visited_this_round) == 0:
            break

        current_depth = visited_this_round

    ans = current_depth_count - 1
    
    print('answer', ans)
    return ans

assert solve(example_input) == 4

assert solve(example2) == 8

with open('input.txt', 'rt') as f:
    ans = solve(f.read())

    assert ans > 6866
    assert ans > 6867
    assert ans == 6870