# example = """
# ..............
# .......#...#..
# ..............
# ..#....#......
# ..............
# ..#......#....
# ..............
# .........#.#..
# ..............
# """

example = """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

def parse_coords(i: str):
    coords = []

    # y = 0
    # for line in i.splitlines():
    #     x = 0
    #     for c in line:
    #         if c == '#':
    #             coords.add((x, y))

    #         x += 1
    #     y += 1

    for line in i.splitlines():
        x, y = line.split(',')
        x = int(x)
        y = int(y)
        coords.append((x, y))
    
    return coords

def get_green_tile_spans(coords: list):
    spans = set()
    for idx in range(len(coords)):
        before = coords[idx - 1]
        current = coords[idx]
        after = coords[(idx + 1) % len(coords)]

        spans.add((before, current))
        spans.add((current, after))

    return spans

def walk_span(p1, p2):
    # print("walking", p1, "to", p2)
    if p1[0] == p2[0]:
        # walks y direction
        x = p1[0]
        y_min = min(p1[1], p2[1])
        y_max = max(p1[1], p2[1])
        for y in range(y_min, y_max + 1):
            # print("\t", (x, y))
            yield (x, y)
    # else:
    elif p1[1] == p2[1]:
        # walks y direction
        y = p1[1]
        x_min = min(p1[0], p2[0])
        x_max = max(p1[0], p2[0])
        for x in range(x_min, x_max + 1):
            # print("\t", (x, y))
            yield (x, y)
    else:
        assert False, f"bad points to walk! {p1} {p2}"

# this probably will not work, but lets see??
# this does not work - it quickly gets out of hand quickly
def flood_fill(spans, initial_fill_point):
    green_or_red_spaces = set()
    
    # establish the boundaries
    for span in spans:
        p1, p2 = span
        for p in walk_span(p1, p2):
            green_or_red_spaces.add(p)

    to_add_queue = [initial_fill_point]
    to_add_set = set()
    to_add_set.add(initial_fill_point)

    while len(to_add_queue) > 0:
        print("len of to_add_queue", len(to_add_queue), len(to_add_set), "len of set", len(green_or_red_spaces))
        candidate = to_add_queue.pop()
        to_add_set.remove(candidate)

        assert len(to_add_queue) == len(to_add_set)
        # assert len(to_add_queue) < 10

        green_or_red_spaces.add(candidate)

        x, y = candidate

        to_consider = [
            (x + 1, y),
            (x - 1, y),
            (x, y + 1),
            (x, y - 1)
        ]
        
        for c in to_consider:
            # if we hit here we went out of bounds
            assert c[0] > 0 and c[1] > 0

            if c in green_or_red_spaces:
                continue

            if c in to_add_set:
                continue

            to_add_queue.append(c)
            to_add_set.add(c)

    return green_or_red_spaces   


def fill_spans(spans):
    green_or_red_spaces = set()
    
    # establish the boundaries
    for span in spans:
        p1, p2 = span
        for p in walk_span(p1, p2):
            green_or_red_spaces.add(p)

    return green_or_red_spaces


def in_bounds(p, m):
    # return 0 <= x <= m
    return (0 <= p[0] <= m[0]) and (0 <= p[1] <= m[1])


def check_point_surrounded(p, green_or_red_spaces: set, max_dimension, surround_cache, bad_cache):
    x, y = p

    visited_points = set()

    if p in surround_cache:
        return True

    if p in bad_cache:
        return False

    # up
    for a in range(max_dimension[1]):
        consider = (x, y + a)
        if consider in green_or_red_spaces:
            break

        if consider in surround_cache:
            break

        if consider in bad_cache:
            return False

        visited_points.add(consider)

        # if we run out of bounds, then not surrounded
        if in_bounds(consider, max_dimension) == False:
            # bad_cache.update(visited_points)
            bad_cache.add(p)
            # print('not surrounded because', consider, 'was oob, visited', visited_points)
            return False

    # down
    for a in range(max_dimension[1]):
        consider = (x, y - a)
        if consider in green_or_red_spaces:
            break

        if consider in surround_cache:
            break

        if consider in bad_cache:
            return False

        visited_points.add(consider)

        # if we run out of bounds, then not surrounded
        if in_bounds(consider, max_dimension) == False:
            # bad_cache.update(visited_points)
            bad_cache.add(p)
            # print('not surrounded because', consider, 'was oob, visited', visited_points)
            return False

    # left
    for a in range(max_dimension[0]):
        consider = (x - a, y)
        if consider in green_or_red_spaces:
            break

        if consider in surround_cache:
            break

        if consider in bad_cache:
            return False

        visited_points.add(consider)

        # if we run out of bounds, then not surrounded
        if in_bounds(consider, max_dimension) == False:
            # bad_cache.update(visited_points)
            bad_cache.add(p)
            # print('not surrounded because', consider, 'was oob, visited', visited_points)
            return False

    # right
    for a in range(max_dimension[0]):
        consider = (x + a, y)
        if consider in green_or_red_spaces:
            break

        if consider in surround_cache:
            break

        if consider in bad_cache:
            return False

        visited_points.add(consider)

        # if we run out of bounds, then not surrounded
        if in_bounds(consider, max_dimension) == False:
            # bad_cache.update(visited_points)
            bad_cache.add(p)
            # print('not surrounded because', consider, 'was oob, visited', visited_points)
            return False

    for visited in visited_points:
        surround_cache.add(visited)

    return True

# build bsp
def build_bsp(coords):
    
    conditions = []

    for coord_idx in range(len(coords)):
        previous_point = coords[coord_idx - 1]
        current_point = coords[coord_idx]
        next_point = coords[(coord_idx + 1) % len(coords)]

        if previous_point[0] == current_point[0]:
            # x axis is the same, so movement is +y or -y
            # the next point's x should be the facing direction
            
            movement = ''
            if current_point[0] < next_point[0]:
                movement = '+x'
            elif current_point[0] > next_point[0]:
                movement = '-x'
            else:
                print(previous_point, current_point, next_point)
                assert False, "x colinnear points?"

            # x coordinate, and indicates if the point should be >= or <=
            condition = (current_point[0], movement)
        elif previous_point[1] == current_point[1]:

            # y axis is the same, so movement is +x or -x
            
            movement = ''
            if current_point[1] < next_point[1]:
                movement = '+y'
            elif current_point[1] > next_point[1]:
                movement = '-y'
            else:
                print(previous_point, current_point, next_point)
                assert False, "y colinnear points?"

            # y coordinate, and indicates if the point should be >= or <=
            condition = (current_point[1], movement)

        else:
            assert False, "dunno"

        conditions.append(condition)

    print('bsp', conditions)
    return conditions


# I dont think this will work...
def simplify_bsp(bsp): # not actually a BSP
    bsp_simple = []
    
    # -x
    max_x = 0
    # +x 
    min_x = 99999999999999999999999

    # -y
    max_y = 0
    # +y
    min_y = 99999999999999999999999


    for (x_or_y, movement) in bsp:
        if movement == '-x':
            max_x = max(max_x, x_or_y)
        
        if movement == '+x':
            min_x = min(min_x, x_or_y)

        if movement == '-y':
            max_y = max(max_y, x_or_y)
        
        if movement == '+y':
            min_y = min(min_y, x_or_y)


# this does not work because I am not building my BSP correctly?
# what about if I just check for at least one of these conditions??
def check_point_surrounded_bsp(p, bsp_conditions, border_set: set):
    
    if p in border_set:
        return True

    movement_conditions = set()

    for condition in bsp_conditions:

        x_or_y, movement = condition

        if movement == '+x':
            if (p[0] > x_or_y):
                movement_conditions.add(movement)
        
        if movement == '-x':
            if (p[0] < x_or_y):
                movement_conditions.add(movement)
        
        if movement == '+y':
            if (p[1] > x_or_y):
                movement_conditions.add(movement)
        
        if movement == '-y':
            if (p[1] < x_or_y):
                movement_conditions.add(movement)

        if len(movement_conditions) == 4:
            return True

    #return len(movement_conditions) == 4 
    return False


# def check_good_rect(p1, p2, green_or_red_spaces: set, max_dimension, surrounded_points, bad_cache):
# def check_good_rect(p1, p2, bsp, green_or_red_spaces):
def check_good_rect(p1, p2, green_or_red_spaces, max_dimension, surrounded_points, bad_cache):
    corners = [
        p1,
        (p1[0], p2[1]),
        p2,
        (p2[0], p1[1]),
    ]

    
    # surrounded_points = set()

    # check all corners to see if they are either
    # on a red/green space
    # of if we walk in all 4 directions, until the max, we end up hitting a red or green space
    for p in corners:

        # if check_point_surrounded_bsp(p, bsp, green_or_red_spaces):
        #     continue

        # check if directly overlapping
        if p in green_or_red_spaces:
            continue

        # check cache
        if p in surrounded_points:
            continue

        # if not directly overlapping, check each dimension to ensure it hits
        # one of the red or green spaces
        if check_point_surrounded(p, green_or_red_spaces, max_dimension, surrounded_points, bad_cache):
            surrounded_points.add(p)
            continue
     
        # otherwise
        # print('point', p, 'was not valid')

        # print('bad corner!')
        # otherwise, not valid
        return False

    # walk all points in the corners and check that they are all valid too
    for i in range(len(corners)):
        before = corners[i - 1]
        current = corners[i]

        # print('considering edge', before, current)

        for p in walk_span(before, current):

            # if check_point_surrounded_bsp(p, bsp, green_or_red_spaces):
            #     continue

            if p in green_or_red_spaces:
                continue

            # check cache
            if p in surrounded_points:
                continue

            if check_point_surrounded(p, green_or_red_spaces, max_dimension, surrounded_points, bad_cache):
                surrounded_points.add(p)
                continue

            # print('                                bad edge!')

            return False

    # print('                                           good')
    return True


def find_area(p1, p2):
    dx = abs(p1[0] - p2[0]) + 1
    dy = abs(p1[1] - p2[1]) + 1

    return dx * dy

def translate_coords(coords):
    # stole this idea from someone on reddit
    # to map the problem space coords into smaller numbers -> reduces the gaps in the numbers
    # this could probably have saved me a lot of time
    x_coords = sorted([x[0] for x in coords])
    y_coords = sorted([x[1] for x in coords])

    # now these are sorted
    new_coords = []
    for idx in range(len(coords)):
        old_coord = coords[idx]

        x = x_coords.index(old_coord[0])
        y = y_coords.index(old_coord[1])
        new_coords.append((x, y))
    
    return new_coords, x_coords, y_coords

def translate_back(coord, x_coords, y_coords):
    cx, cy = coord
    x = x_coords[cx]
    y = y_coords[cy]
    return (x, y)


def solve(i: str) -> int:
    answer = 0
    i = i.strip()

    # I parsed the wrong thing the first go
    coords = parse_coords(i)
    coords, x_coords, y_coords = translate_coords(coords)
    # coords_set = set(coords)

    spans = get_green_tile_spans(coords)

    max_x = 0
    max_y = 0
    for c in coords:
        max_x = max(max_x, c[0])
        max_y = max(max_y, c[1])
        # max_dimension = max(max_dimension, c[1])
    max_dimension = (max_x, max_y)
    print('max dimension', max_dimension)

    # this does not work - way too big

    # flood_fill_initial = (coords[0][0] + 1, coords[0][1] + 1)
    # green_or_red_spaces = flood_fill(spans, flood_fill_initial)

    green_or_red_spaces = fill_spans(spans)

    # instead, from the direction of each of the corners, walk to see if we hit
    # either a green span, or max_dimension or 0

    max_area = 0
    # areas = {}
    already_considered = set()

    surrounded_points = set()
    # known bad points
    bad_cache = set()

    idx = 0
    # use min and max of x coords just so decrease the amount of times we need to consider
    # the edges on smaller inner rectangles

    fwd_sorted = sorted(coords)
    reverse_sorted = sorted(coords, reverse=True)

    dont_bother_points = set()

    bsp = build_bsp(coords)

    for p1 in fwd_sorted:
        print('idx', idx, 'of', len(coords) - 1, ' ~', 100 * (idx/(len(coords) - 1)), '% considered =', len(already_considered))
        idx += 1

        # if p1 in dont_bother_points:
        #     continue

        for p2 in reverse_sorted:

            # if p2 in dont_bother_points:
            #     continue

            if p1 == p2:
                continue

            if (p1, p2) in already_considered or (p2, p1) in already_considered:
                continue

            if not check_good_rect(p1, p2, green_or_red_spaces, max_dimension, surrounded_points, bad_cache):
                continue
            #if not check_good_rect(p1, p2, bsp, green_or_red_spaces):
            #       continue
            
            p1_real = translate_back(p1, x_coords, y_coords)
            p2_real = translate_back(p2, x_coords, y_coords)
            a = find_area(p1_real, p2_real)
            # areas[p1, p2] = a
            already_considered.add((p1, p2))
            # print(p1, '->', p2, '=', a)

            if a > max_area:

                # print('checking rect', p1, p2)

                # check if the rect is good only if the area is greater

                # are there rectangles which are fully contained within p1 and p2?
                # probably not.. given that these are all verticies of the outer bound
                # and any inner ones would have to be really dense points - not sure if
                # this impacts anything

                # this could probably have been a binary search
                # where each segment faces in the direction of the next turn
                # assumes there aren't points that are #...#...#
                # on the same line
                # then to detect if something is in or not, just check to see if the point
                # is lesser

                # actually this is not really a BSP is it

                print('new max between', p1, p2, '=', a)
                max_area = a

                assert max_area < 4581479815
                #                 1088851796
                #                 2422627844

    answer = max_area

    print("answer", answer)
    return answer

assert solve(example) == 24

real = """
97803,50388
97803,51592
97560,51592
97560,52829
98065,52829
98065,54043
97946,54043
97946,55285
98089,55285
98089,56406
97235,56406
97235,57723
97815,57723
97815,58870
97273,58870
97273,59942
96461,59942
96461,61161
96382,61161
96382,62494
96686,62494
96686,63718
96510,63718
96510,64766
95757,64766
95757,65907
95331,65907
95331,67165
95215,67165
95215,68303
94762,68303
94762,69455
94339,69455
94339,70592
93873,70592
93873,71538
93020,71538
93020,72784
92768,72784
92768,73751
91984,73751
91984,74858
91452,74858
91452,75465
90124,75465
90124,76547
89576,76547
89576,77722
89147,77722
89147,78533
88201,78533
88201,79485
87458,79485
87458,80437
86715,80437
86715,81272
85834,81272
85834,82186
85048,82186
85048,83005
84160,83005
84160,84327
83773,84327
83773,85386
83093,85386
83093,85542
81590,85542
81590,86318
80669,86318
80669,87329
79935,87329
79935,88040
78953,88040
78953,88866
78056,88866
78056,89698
77154,89698
77154,89986
75889,89986
75889,91356
75312,91356
75312,91453
73950,91453
73950,91799
72757,91799
72757,92417
71719,92417
71719,93579
70938,93579
70938,93827
69707,93827
69707,94431
68640,94431
68640,95019
67559,95019
67559,95516
66437,95516
66437,95279
65066,95279
65066,95943
64005,95943
64005,96126
62793,96126
62793,96875
61730,96875
61730,97272
60565,97272
60565,97118
59284,97118
59284,96998
58029,96998
58029,97834
56930,97834
56930,98005
55717,98005
55717,97926
54480,97926
54480,98298
53283,98298
53283,97968
52041,97968
52041,98019
50826,98019
50826,98137
49608,98137
49608,98203
48386,98203
48386,97950
47177,97950
47177,97606
45984,97606
45984,97317
44799,97317
44799,97531
43553,97531
43553,96924
42420,96924
42420,97624
41063,97624
41063,96533
40042,96533
40042,96635
38777,96635
38777,96089
37665,96089
37665,95862
36472,95862
36472,95942
35173,95942
35173,95657
33977,95657
33977,94660
33045,94660
33045,94707
31718,94707
31718,94378
30526,94378
30526,93177
29733,93177
29733,93067
28438,93067
28438,92333
27446,92333
27446,91914
26287,91914
26287,91551
25082,91551
25082,90345
24394,90345
24394,90113
23092,90113
23092,89129
22289,89129
22289,88798
21020,88798
21020,87706
20319,87706
20319,87222
19141,87222
19141,86153
18448,86153
18448,85167
17703,85167
17703,84362
16799,84362
16799,83689
15757,83689
15757,82551
15193,82551
15193,81840
14176,81840
14176,80690
13656,80690
13656,79872
12749,79872
12749,79256
11561,79256
11561,78237
10882,78237
10882,77342
10026,77342
10026,76154
9604,76154
9604,75044
9081,75044
9081,74004
8452,74004
8452,72732
8247,72732
8247,71869
7290,71869
7290,70835
6634,70835
6634,69768
6037,69768
6037,68685
5460,68685
5460,67616
4833,67616
4833,66282
4913,66282
4913,65278
4083,65278
4083,63957
4212,63957
4212,62930
3377,62930
3377,61669
3371,61669
3371,60476
3123,60476
3123,59247
3070,59247
3070,58065
2790,58065
2790,56825
2886,56825
2886,55725
1925,55725
1925,54463
2255,54463
2255,53286
1647,53286
1647,52054
1739,52054
1739,50818
2399,50818
2399,50365
94927,50365
94927,48406
2412,48406
2412,47178
2078,47178
2078,45954
2037,45954
2037,44781
2521,44781
2521,43594
2776,43594
2776,42423
3095,42423
3095,41086
2494,41086
2494,39917
2883,39917
2883,38850
3668,38850
3668,37497
3280,37497
3280,36296
3540,36296
3540,35327
4532,35327
4532,34008
4429,34008
4429,33086
5448,33086
5448,31727
5313,31727
5313,30760
6155,30760
6155,29783
6927,29783
6927,28345
6747,28345
6747,27596
7947,27596
7947,26360
8213,26360
8213,25322
8847,25322
8847,24448
9740,24448
9740,23165
9995,23165
9995,22317
10909,22317
10909,21113
11324,21113
11324,20171
12105,20171
12105,19626
13362,19626
13362,18633
14058,18633
14058,17444
14549,17444
14549,16961
15805,16961
15805,15714
16268,15714
16268,15199
17454,15199
17454,13913
17926,13913
17926,13499
19177,13499
19177,12441
19880,12441
19880,11932
21025,11932
21025,11190
21984,11190
21984,10290
22838,10290
22838,9316
23659,9316
23659,8825
24798,8825
24798,8764
26175,8764
26175,7524
26873,7524
26873,7652
28315,7652
28315,6993
29336,6993
29336,6020
30224,6020
30224,5575
31362,5575
31362,5620
32689,5620
32689,4746
33657,4746
33657,4677
34919,4677
34919,4301
36069,4301
36069,4017
37246,4017
37246,3003
38238,3003
38238,2870
39466,2870
39466,2453
40631,2453
40631,2632
41907,2632
41907,2364
43098,2364
43098,2394
44330,2394
44330,2519
45561,2519
45561,2161
46748,2161
46748,2483
47977,2483
47977,2094
49175,2094
49175,1995
50390,1995
50390,2181
51601,2181
51601,2223
52812,2223
52812,2642
53994,2642
53994,1871
55290,1871
55290,2310
56468,2310
56468,2736
57634,2736
57634,2787
58858,2787
58858,2780
60104,2780
60104,3238
61252,3238
61252,4056
62295,4056
62295,3927
63589,3927
63589,4176
64787,4176
64787,4315
66031,4315
66031,5315
66963,5315
66963,5138
68344,5138
68344,6216
69212,6216
69212,6870
70243,6870
70243,7208
71423,7208
71423,7868
72445,7868
72445,8485
73486,8485
73486,8474
74901,8474
74901,9235
75871,9235
75871,10113
76755,10113
76755,10593
77906,10593
77906,11703
78604,11703
78604,12013
79900,12013
79900,13413
80330,13413
80330,13900
81503,13900
81503,14537
82567,14537
82567,15743
83097,15743
83097,16651
83895,16651
83895,17506
84745,17506
84745,17912
86101,17912
86101,18851
86886,18851
86886,20042
87356,20042
87356,20809
88351,20809
88351,21826
89028,21826
89028,23146
89258,23146
89258,23752
90540,23752
90540,24692
91347,24692
91347,26117
91336,26117
91336,27130
92003,27130
92003,27951
93060,27951
93060,29104
93489,29104
93489,30128
94193,30128
94193,31491
94116,31491
94116,32706
94335,32706
94335,33652
95266,33652
95266,34881
95434,34881
95434,36038
95798,36038
95798,37196
96162,37196
96162,38331
96626,38331
96626,39426
97310,39426
97310,40668
97359,40668
97359,41849
97707,41849
97707,43108
97569,43108
97569,44376
97218,44376
97218,45527
97840,45527
97840,46776
97425,46776
97425,47939
98400,47939
98400,49175
97914,49175
97914,50388
"""

answer = solve(real)
print("answer", answer)
assert answer < 4581479815