example_input = """
RL

AAA = (BBB, CCC)
BBB = (DDD, EEE)
CCC = (ZZZ, GGG)
DDD = (DDD, DDD)
EEE = (EEE, EEE)
GGG = (GGG, GGG)
ZZZ = (ZZZ, ZZZ)
""".strip()

def parse_input(input_text: str):
    lines = input_text.splitlines()
    instructions = lines[0]
    directions = {}

    for idx in range(2, len(lines)):
        l = lines[idx]
        print('line', l)
        # assumption is that all nodes are 3 chars long
        src = l[0:3]
        left = l[7:10]
        right = l[12:15]

        if len(src) == 0:
            continue

        directions[src] = (left, right)
    print('parsed instructions', instructions)
    print('and map:', directions)
    return instructions, directions

def solve(input_text: str):

    instructions, directions = parse_input(input_text)
    step_count = 0
    current = 'AAA'

    while current != 'ZZZ':
        current_instruction = instructions[step_count % len(instructions)]
        step_count += 1

        if current_instruction == 'L':
            next = directions[current][0]
        else:
            next = directions[current][1]
        
        print(f"step {step_count} ({current_instruction}) {current} -> {next}")
        current = next

    print(f'answer in {step_count} steps')
    return step_count

assert solve(example_input) == 2

example_2 = """
LLR

AAA = (BBB, BBB)
BBB = (AAA, ZZZ)
ZZZ = (ZZZ, ZZZ)
""".strip()

assert solve(example_2) == 6

with open('input.txt', 'rt') as f:
    solve(f.read().strip())