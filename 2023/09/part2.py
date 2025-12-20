example_input = """
0 3 6 9 12 15
1 3 6 10 15 21
10 13 16 21 30 45
""".strip()

def parse_input(input: str):
    sequences = []
    for line in input.splitlines():
        sequences.append([int(x) for x in line.split()])
    return sequences

def all_zero(sequence: list):
    for x in sequence:
        if x != 0:
            return False
    return True

def find_delta(sequence: list):
    deltas = []
    for idx in range(1, len(sequence)):
        deltas.append(sequence[idx] - sequence[idx - 1])
    return deltas

def examine_sequence(sequence: list):
    steps = [sequence]
    current_step = sequence

    while not all_zero(current_step):
        current_step = find_delta(current_step)
        steps.append(current_step)

    print('got sequences', steps)
    return steps

# def extrapolate_steps(steps: list):
#     len_steps = len(steps)

#     zeros = steps[len_steps - 1]
#     zeros.append(0)

#     for step_idx in range(len_steps - 2, -1, -1):
#         print('extrapolating for', step_idx, steps[step_idx])
#         # get the last val from the previous delta
#         prev_step = steps[step_idx + 1]
#         prev_delta = prev_step[-1]

#         # get the last val from the current step
#         left_delta = steps[step_idx][-1]

#         new_val = prev_delta + left_delta
#         steps[step_idx].append(new_val)
    
#     print('extrapolated', steps)

#     ans = steps[0][-1]
#     print('new val is', ans)
#     return ans

def extrapolate_backwards(steps: list):
    len_steps = len(steps)

    zeros = steps[len_steps - 1]
    zeros.append(0)

    for step_idx in range(len_steps - 2, -1, -1):
        print('extrapolating for', step_idx, steps[step_idx])
        # get the last val from the previous delta
        prev_step = steps[step_idx + 1]
        prev_delta = prev_step[0]

        # get the last val from the current step
        # this is actually the right
        left_delta = steps[step_idx][0]

        new_val = -prev_delta + left_delta
        steps[step_idx].insert(0, new_val)
    
    print('extrapolated', steps)

    ans = steps[0][0]
    print('new val is', ans)
    return ans

def solve(input: str):
    sequences = parse_input(input)
    total_ans = 0

    for seq in sequences:
        steps = examine_sequence(seq)
        ans = extrapolate_backwards(steps)
        print('sequence', seq, 'got ans', ans)

        total_ans += ans

    print('total answer', total_ans)
    return total_ans

assert solve(example_input) == 2


with open('input.txt', 'rt') as f:
    solve(f.read().strip())