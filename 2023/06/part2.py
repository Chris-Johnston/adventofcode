
# actually the real input is not that much so I'm just going to write this down
example = """
Time:      7  15   30
Distance:  9  40  200
"""

example_input = [
    # milliseconds, distance
    # 7 milliseconds in 9 millimeters
    (71530, 940200)
]

def check_time(time, distance):
    valid_hold_times = []
    for held_time in range(time):
        remaining_time = time - held_time
        rate = held_time
        travelled_time = rate * remaining_time

        if travelled_time > distance:
            # new record
            valid_hold_times.append(held_time)
    return len(valid_hold_times)

def solve(input):
    answer = 1
    for time, distance in input:
        num_times = check_time(time, distance)
        answer *= num_times
    
    print('answer', answer)
    return answer

assert solve(example_input) == 71503

# Time:        38     67     76     73
#Distance:   234   1027   1157   1236

real_input = [
    (38677673, 234102711571236)
]

# there is a better math-y solution for this, but also it took like 5 seconds to run anyways..
print('answer', solve(real_input))