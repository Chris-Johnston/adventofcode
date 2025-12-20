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
    game_number = int(line[5:idx])
    winning_numbers, picked_numbers = line[idx + 1:].split('|')

    winning_numbers = set([int(x) for x in winning_numbers.split()])
    picked_numbers = set([int(x) for x in picked_numbers.split()])

    matching_numbers = winning_numbers.intersection(picked_numbers)
    matches = len(matching_numbers)

    score = 0
    if matches == 0:
        score = 0
    else:
        # oops
        # score = pow(2, matches - 1)
        score = matches

    print("winning", winning_numbers, "picked", picked_numbers, "had", matches, "matches for score", score)
    return score, game_number

def solve(input):
    scores = {}

    max_game = 0

    count_cards = []

    # get the count of matching numbers to determine the
    # copy of next winning cards (so that I don't have to parse
    # input more than once)
    for line in input.splitlines():
        score, game_number = parse_line(line)
        print('game', game_number, 'had score', score)
        scores[game_number - 1] = score
        max_game = game_number

    print('scores:', scores)

    # initialize count_cards
    count_cards = [1] * max_game
    print('count cards', count_cards)

    for game in range(max_game):
        current_count = count_cards[game]
        score = scores[game]

        for x in range(score):
            # multiply by the current count of the card
            count_cards[game + x + 1] += current_count

    print("resulting count", count_cards)

    s = sum(count_cards)
    
    print("answer", s)
    return s

assert solve(example_input) == 30

with open('input.txt', 'rt') as f:
    solve(f.read().strip())