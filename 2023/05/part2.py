import re

example_input = """
seeds: 79 14 55 13

seed-to-soil map:
50 98 2
52 50 48

soil-to-fertilizer map:
0 15 37
37 52 2
39 0 15

fertilizer-to-water map:
49 53 8
0 11 42
42 0 7
57 7 4

water-to-light map:
88 18 7
18 25 70

light-to-temperature map:
45 77 23
81 45 19
68 64 13

temperature-to-humidity map:
0 69 1
1 0 69

humidity-to-location map:
60 56 37
56 93 4
""".strip()

def parse_seeds(input):
    seeds = set()
    m = re.match(r'seeds: ([\d ]+)', input)

    pairs = re.findall(r'(\d+) (\d+) ?', str(m.group(1)))
    for start, l in pairs:
        start = int(start)
        l = int(l)
        print('pair goes from', start, 'to', start + l)
        # probably cannot brute force this but I will try anyways
        for x in range(l):
            seeds.add(start + x)

    print('there are', len(seeds))
    #return [int(n) for n in m.group(1).split()]

    # this does not work because it tries to add multiple million seeds
    # and so we run out of memory
    # the solution for this is probably working backwards?
    # can't just take the min result for each step, because this wouldn't
    # always match

    # probably need to be smarter and need to calculate the
    # ranges of numbers which can be produced
    # so if the seeds produce the range 0-4 and this gets split out
    # into 0-2, 6-7, then we continue doing this throughout
    # and then find the min of all of these ranges



    return seeds

def parse_x_to_y(input):

    # key is from
    # and the value is a dict where there is a key "to"
    # and a key "ranges"
    conversions = {}

    matches = re.findall(r'(\w+)\-to\-(\w+) map:\n([\d \n]+\n)', input)
    for m in matches:
        # print(m)

        x = m[0]
        y = m[1]

        conversions[x] = {
            'to': y,
            'ranges': []
        }

        # print(x, 'to', y)
        ranges = m[2].splitlines()
        for r in ranges:
            if len(r.strip()) == 0:
                continue
            
            # min and max are swapped doesnt matter here
            r_min, r_max, r_range = [int(x) for x in r.strip().split()]
            # print('min', r_min, 'max', r_max, 'range', r_range)

            conversions[x]['ranges'].append((r_min, r_max, r_range))

    return conversions



# this will have to be redone to accept an input set of ranges
# and an output set of ranges
def map(input: int, ranges: list):
    # ranges is r_min, r_max, r_range
    # oops actually is r_max, r_min, r_range
    
    for r_max, r_min, r_range in ranges:
        print('input', input, 'between', r_min, r_min + r_range)
        if r_min <= input <= (r_min + r_range):
            delta = input - r_min
            print('\t delta of', delta, 'to get', r_max + delta)
            return r_max + delta
    
    return input

assert map(0, [(50, 98, 2), (52, 50, 48)]) == 0
assert map(48, [(50, 98, 2), (52, 50, 48)]) == 48
assert map(49, [(50, 98, 2), (52, 50, 48)]) == 49
assert map(50, [(50, 98, 2), (52, 50, 48)]) == 52
assert map(51, [(50, 98, 2), (52, 50, 48)]) == 53
assert map(96, [(50, 98, 2), (52, 50, 48)]) == 98
assert map(98, [(50, 98, 2), (52, 50, 48)]) == 50
assert map(99, [(50, 98, 2), (52, 50, 48)]) == 51


print('seeds', parse_seeds(example_input))
print('parse', parse_x_to_y(example_input))

def solve(input):
    lowest_location = None

    conversions = parse_x_to_y(input)

    for seed in parse_seeds(input):
        print('seed', seed)
        next_conversion = 'seed'
        val = seed

        while next_conversion != 'location':
            # convert into the next using ranges
            val = map(val, conversions[next_conversion]['ranges'])
            next_conversion = conversions[next_conversion]['to']

            print('converted into', next_conversion, val)
        
        if lowest_location is None or val < lowest_location:
            lowest_location = val

    print("ANSWER", lowest_location)
    return lowest_location

assert solve(example_input) == 46

with open('input.txt', 'rt') as f:
    solve(f.read())