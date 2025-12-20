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
        if line[0] == 'L':
            # subtract
            position -= int(line[1:])

        elif line[0] == 'R':
            # add
            position += int(line[1:])
        else:
            print(line)
            raise "invalid"

        position %= 100
        print(line, position)
        if position == 0:
            answer += 1

    print("answer", answer)
    return answer

assert solve(example, starting) == 3

problem = ''
with open('input.txt') as f:
    problem = f.read()

solve(problem, starting)