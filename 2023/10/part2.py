# this doesn't work, going to pause and maybe (probably not) revisit this later

example_input = """
...........
.S-------7.
.|F-----7|.
.||.....||.
.||.....||.
.|L-7.F-J|.
.|..|.|..|.
.L--J.L--J.
...........
""".strip()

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

NORTH = (0, -1)
SOUTH = (0, 1)
EAST = (1, 0)
WEST = (-1, 0)

def get_adjacent(coord, map):
    # first get possible neighboring coords, and then filter to those
    # which aren't in the map
    neighboring_deltas = []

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

def add_delta(coord, delta):
    return (coord[0] + delta[0], coord[1] + delta[1])

def in_bounds(coord):
    for dim in coord:
        if dim < 0 or dim > 150:
            return False
    return True

def is_coord_already_considered(coord, islands: list):
    for island in islands:
        if coord in island:
            return True
    return False

NORTH_HALF = (0, -0.5)
SOUTH_HALF = (0, 0.5)
EAST_HALF = (0.5, 0)
WEST_HALF = (-0.5, 0)

def flood_fill_island(coord, delta1, delta2, map):
    inbounds = True # until the outside boundary is hit

    # offset by 0.5 in two directions so that it's not starting on a wall
    offset_coord = add_delta(coord, delta1)
    offset_coord = add_delta(offset_coord, delta2)

    # the current 'island' to flood
    walked_coordinates = set()

    # real void coordinates
    walked_real_coordinates = set()

    # the set of coordinates to eval
    eval_coords = [offset_coord]

    # only if there is no wall between current coord and the direction, then add it
    # and if the coord is integer and not in map, then it's a space and up for grabs
    # but if at any point this reaches OOB, then this island is out of bounds

    print('evaling', coord, 'with delta', delta1, ':', offset_coord)

    while len(eval_coords) > 0:
        eval_coord = eval_coords.pop()
        print('evaling coord', eval_coord)

        for dir, is_horizontal in [(NORTH_HALF, False), (SOUTH_HALF, False), (EAST_HALF, True), (WEST_HALF, True)]:
            look_coord = add_delta(eval_coord, dir)

            if not in_bounds(look_coord) and inbounds:
                print("whoopsies went out of bounds at", look_coord)
                # not going to shortcircuit to make sure this flood fill is complete
                inbounds = False

                # actually yes I will
                return inbounds, walked_coordinates, walked_real_coordinates
                

            # skip visited coords
            if look_coord in walked_coordinates:
                continue

            wall_check = (-0.5, 0, 0.5)

            if look_coord[0] % 1 == 0.5 and look_coord[1] % 1 == 0.5:
                 continue

            if look_coord[0] % 1 == 0.5 or look_coord[1] % 1 == 0.5:

                found_wall = False
                if is_horizontal:
                    # meaning that we are moving in the horizontal direction,
                    # so this needs to check (-0.5, 0, 0.5) in the y direction for any walls to avoid running into them
                    for delta_wall in wall_check:
                        wall_coord = add_delta(look_coord, (0, delta_wall))
                        if wall_coord in map:
                            found_wall = True
                else:
                    for delta_wall in wall_check:
                        wall_coord = add_delta(look_coord, (delta_wall, 0))
                        if wall_coord in map:
                            found_wall = True

                if found_wall:
                    # do not add this coordinate because there was a wall in the way
                    continue

                # the coordinate is not on the grid and so it's always open
                walked_coordinates.add(look_coord)
                eval_coords.append(look_coord)
            
            if look_coord[0] % 1 == 0.0 and look_coord[1] % 1 == 0.0:
                if not look_coord in map:
                    # aligned to the grid and this is not a wall
                    print('found inbound coordinate at', look_coord)
                    walked_real_coordinates.add(look_coord)

    return inbounds, walked_coordinates, walked_real_coordinates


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

    # part 2 - find the interior space which is fully enclosed by the pipes
    ans = -1

    # islands = []

    # going to walk all of the points along the path
    # and check the neighboring points as candidates
    # for each point, walk all of the adjacent points until we find that it's completely
    # enclosed, call this an "island"

    real_inbound_coordinates = set()

    for delta1, delta2 in [(NORTH_HALF, EAST_HALF), (NORTH_HALF, WEST_HALF), (SOUTH_HALF, EAST_HALF), (SOUTH_HALF, WEST_HALF)]:
        inbounds, walked_coordinates, walked_real_coordiantes = flood_fill_island(starting_coord, delta1, delta2, map)

        if inbounds:
            real_inbound_coordinates = real_inbound_coordinates | walked_real_coordiantes
    
    print('found inbound coordiantes', real_inbound_coordinates)
    ans = len(real_inbound_coordinates)

    # for path_node in depths.keys():
    #     for delta in [NORTH, SOUTH, EAST, WEST]:
    #         neighbor_coord = add_delta(path_node, delta)
    #         if neighbor_coord not in map and in_bounds(neighbor_coord):
    #             # void space which is in bounds

    #             # already considered this point
    #             if is_coord_already_considered(neighbor_coord, islands):
    #                 continue

    #             # if not, flood fill from this point until completely enclosed
    #             # to get the island and as long as it doesn't reach out of bounds

    #             # actually - not sure if this works... since interior areas
    #             # would still be counted even if they are not part of it

                
    #             # idea 2: could pick a point which is 0.5 0.5 away from the starting
    #             # point, and then flood fill from there and check that we do not cross
    #             # any boundaries while filling

    #             # cheated a bit and saw that pick's theorem and shoelace formula are used
    #             # going to try my flood fill for now


    
    print('answer', ans)
    return ans

assert solve(example_input) == 4

with open('input.txt', 'rt') as f:
    ans = solve(f.read())

    assert ans > 6866
    assert ans > 6867
    assert ans == 6870