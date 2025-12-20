import math
import fractions

example_input = """
LR

11A = (11B, XXX)
11B = (XXX, 11Z)
11Z = (11B, XXX)
22A = (22B, XXX)
22B = (22C, 22C)
22C = (22Z, 22Z)
22Z = (22B, 22B)
XXX = (XXX, XXX)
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

def all_endwith_z(nodes: list):
    for x in nodes:
        if x[2] != 'Z':
            return False
    return True

def solve(input_text: str):

    instructions, directions = parse_input(input_text)
    # step_count = 0

    starting_nodes = []

    for node in directions.keys():
        if node[2] == 'A':
            starting_nodes.append(node)
    # cannot do this
    print('starting at', starting_nodes)

    distances = []

    for starting_node in starting_nodes:

        print('starting node at:', starting_node)
        current = starting_node
        step_count = 0

        while current[2] != 'Z':
            current_instruction = instructions[step_count % len(instructions)]
            step_count += 1

            # print('current step on', current)
            c = current

            if current_instruction == 'L':
                next = directions[c][0]
            else:
                next = directions[c][1]
            
            # print(f"step {step_count} ({current_instruction}) {c} -> {next}")
            
            current = next
        print("took", step_count, "to get to Z state", next)

        distances.append(step_count)

    # print(f'answer in {step_count} steps')
    print("distances", distances) # need to get the LCM of these
    ans = math.lcm(*distances) # requiers newer than 3.11

    print('answer', ans)

    return ans

assert solve(example_input) == 6

with open('input.txt', 'rt') as f:
    ans = solve(f.read().strip())
    # too high
    assert ans < 24085386913221873651759779
    assert ans == 17099847107071