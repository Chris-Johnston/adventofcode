example_input = """
Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53
Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19
Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1
Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83
Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36
Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11
""".strip()

def parse_line(line):
    idx = line.index(':')
    winning_numbers, picked_numbers = line[idx + 1:].split('|')

    winning_numbers = set([int(x) for x in winning_numbers.split()])
    picked_numbers = set([int(x) for x in picked_numbers.split()])

    matching_numbers = winning_numbers.intersection(picked_numbers)
    matches = len(matching_numbers)

    score = 0
    if matches == 0:
        score = 0
    else:
        score = pow(2, matches - 1)

    print("winning", winning_numbers, "picked", picked_numbers, "had", matches, "matches for score", score)
    return score

def solve(input):
    sum = 0
    for line in input.splitlines():
        score = parse_line(line)
        sum += score
    
    print("answer", sum)
    return sum

assert solve(example_input) == 13

with open('input.txt', 'rt') as f:
    solve(f.read().strip())