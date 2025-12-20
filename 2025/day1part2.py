example = """
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""

starting = 50

def solve(inputs: str, starting):
    answer = 0
    position = starting
    lines = inputs.strip().splitlines()
    for line in lines:
        direction = line[0]
        assert direction == 'L' or direction == 'R'

        rotate = int(line[1:])

        starting_position = position

        if direction == 'L':
            position -= rotate

        else:
            position += rotate
        
        if position == 0:
            # landed directly on zero
            print('landed directly on zero')
            answer += 1
        else:
            # wrapped into negative
            if position < 0 and starting_position != 0:
                print('wrapped to negative')
                answer += 1

            abs_position = abs(position)
            if abs_position >= 100:
                print('multiple loops')
                answer += abs_position // 100
        
        # print('answer', answer)
        print(direction, rotate, 'pos', position, '=', position % 100, 'answer', answer)
        # wrap around
        position %= 100


        # amount = int(line[1:])
        # rotate = amount % 100
        # mult = (amount - rotate) // 100
        # if line[0] == 'L':
        #     if position != 0 and ((position - rotate) <= 0):
        #         answer += (1 + mult)
        #     # subtract
        #     position -= amount
        # elif line[0] == 'R':
        #     if (position + rotate) >= 100:
        #         answer += (1 + mult)

        #     # add
        #     position += rotate
        # else:
        #     print(line)
        #     raise "invalid"

        # position %= 100
        # print(line, "pos", position, "answer", answer)
        # if position == 0:
        #     answer += 1

    print("answer", answer)
    return answer

assert solve(example, starting) == 6

problem = ''
with open('input.txt') as f:
    problem = f.read()

test = solve("""
L50
R845
""", 50)
assert test == 9


final_answer = solve(problem, starting)
assert final_answer != 2302
assert final_answer != 5118
assert final_answer != 5766

assert final_answer == 5961