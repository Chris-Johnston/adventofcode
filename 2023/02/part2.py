example_input = """
Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green
""".strip()

def parse_game(line):
    print('parsing game', line)

    game, sets = line.split(':')
    game_id = int(game[5:])

    max_count = {
        'green': 0,
        'red': 0,
        'blue': 0,
    }

    for set in sets.split(';'):
        
        for n in set.split(','):
            # set totals
            total = {
                'green': 0,
                'red': 0,
                'blue': 0,
            }

            #print('n', n)
            num, color = n.strip().split(' ')
            num = int(num)

            if color in total:
                total[color] += num
            else:
                total[color] = 0

            # possible = False
            # if total['red'] <= 12 and total['green'] <= 13 and total['blue'] <= 14:
            #     possible = True
            
            # if not possible:
            #     break
            for c in ['red', 'green', 'blue']:
                if c in max_count:
                    if total[c] > max_count[c]:
                        print('max', c, 'is', total[c])
                        max_count[c] = total[c]
                else:
                    max_count[c] = total[c]
    
    power = max_count['red'] * max_count['green'] * max_count['blue']
    print('game id', game_id, 'had power', power)
    
    # print('game', game_id, 'is possible?', possible, 'totals:', total)
    return game_id, power

def solve(input):
    sum = 0
    for game in input.splitlines():
        game_id, power = parse_game(game)
        sum += power
    print('answer', sum)
    return sum

assert solve(example_input) == 2286

with open('input.txt', 'rt') as f:
    text = f.read()
    solve(text)