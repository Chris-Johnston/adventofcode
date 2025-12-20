from functools import cmp_to_key

# hand bid
example_input = """
32T3K 765
T55J5 684
KK677 28
KTJJT 220
QQQJA 483
""".strip()

# high to low
# A K Q J T 9 8 7 6 5 4 3 2 J
# five of a kind
# four of a kind
# full house
# three of a kind
# two pair
# one pair
# high card (all cards are distinct, not one card higher)

# tie breaker by comparing cards in order

# then will sort the list by their hand and then assign rank

def get_hand_type(hand):
    # make a dict and count
    hand_dict = {}
    for c in hand:
        if c in hand_dict:
            hand_dict[c] += 1
        else:
            hand_dict[c] = 1

    if 'J' in hand_dict and hand_dict['J'] != 5:
        print('has joker')

        joker_count = hand_dict['J']

        # find the key with the max value to add to the list
        max_key = None
        max_v = None
        for k, v in hand_dict.items():
            if k == 'J':
                continue

            if max_v == None:
                max_key = k
                max_v = v
            elif v > max_v:
                max_key = k
                max_v = v
        
        print('adding', joker_count, 'to key', max_key)
        del hand_dict['J']

        hand_dict[max_key] += joker_count

    # get the list of values and then sort them from the dict
    counts = hand_dict.values()
    counts = sorted(counts)
    # print('hand', hand_dict, 'counts', counts)


    if counts == [5]:
        # five of a kind
        return 7
    if counts == [1, 4]:
        # four
        return 6
    if counts == [2, 3]:
        # full house
        return 5
    if counts == [1, 1, 3]:
        # three of a kind
        return 4
    if counts == [1, 2, 2]:
        # two pair
        return 3
    if counts == [1, 1, 1, 2]:
        # one pair
        return 2
    # high card
    return 1
    
assert get_hand_type('AAAAA') == 7
assert get_hand_type('AAAAB') == 6
assert get_hand_type('AAABB') == 5
assert get_hand_type('AAABC') == 4
assert get_hand_type('AABBC') == 3
assert get_hand_type('AABCD') == 2
assert get_hand_type('ABCDE') == 1

def get_card_value(card):
    cards = 'AKQT98765432J'
    return len(cards) - cards.index(card)

def compare_hands_by_value(left, right):
    for idx in range(len(left)):
        l = left[idx]
        r = right[idx]

        if l != r:
            return get_card_value(l) > get_card_value(r)
        
    # assert no matching
    return None

def compare_hand(item1, item2):

    l_hand = item1[0]
    r_hand = item2[0]

    if l_hand == r_hand:
        return 0
    
    l_type = get_hand_type(l_hand)
    r_type = get_hand_type(r_hand)

    if l_type == r_type:
        if compare_hands_by_value(l_hand, r_hand):
            return 1
        else:
            return -1
    elif l_type > r_type:
        return 1
    return -1

def solve(input):
    parsed = parse(input)
    # parsed.sort(key=compare_hand)
    parsed = sorted(parsed, key=cmp_to_key(compare_hand))

    cash_money = 0

    for idx in range(len(parsed)):
        rank = idx + 1
        hand, bet = parsed[idx]

        print("rank", rank, "hand", hand)

        print('adding', bet, '*', rank, '=', bet * rank)

        cash_money += bet * rank
    print('cash money', cash_money)
    return cash_money

def parse(input: str):
    r = []
    for line in input.splitlines():
        hand, bet = line.split()
        bet = int(bet)
        r.append((hand, bet))
    return r

assert solve(example_input) == 5905

with open('input.txt', 'rt') as t:
    answer = solve(t.read())

    # the J was in the wrong position
    assert answer < 248138665, "too high"
    assert answer == 247899149