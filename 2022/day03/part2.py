example = """
vJrwpWtwJgWrhcsFMMfFFhFp
jqHRNqRjqzjGDLGLrsFMfFZSrLrFZsSL
PmmdzqPrVvPwwTWBwg
wMqvLMZHhHMvwLHjbvcjnnSBnvTQFn
ttgJtRGJQctTZtZT
CrZsJsPPZsGzwwsLwLmpwMDw
""".strip()

input = open('input.txt').read()

# input = example

def make_set(contents: str) -> set:
    return set(contents)

    # s = set()
    # for x in contents:
    #     s.add(x)
    # return s

def char_to_priority(chr) -> int:
    if 'a' <= chr <= 'z':
        return ord(chr) - ord('a') + 1
    elif 'A' <= chr <= 'Z':
        return ord(chr) - ord('A') + 1 + 26

assert char_to_priority('a') == 1
assert char_to_priority('z') == 26
assert char_to_priority('A') == 27
assert char_to_priority('Z') == 52

sum = 0
group_set = set()

for idx, rucksack in enumerate(input.splitlines()):
    if idx % 3 == 0:
        print('new group')
        group_set = set(rucksack)
    
    group_set.intersection_update(rucksack)

    if idx % 3 == 2:
        # last in the group
        print(group_set)
        group_badge = list(group_set)[0]
        sum += char_to_priority(group_badge)

    # rucksack = rucksack.strip()
    # ruck_len = int(len(rucksack) / 2)

    # first = rucksack[0:ruck_len]
    # second = rucksack[ruck_len:]

    # first_set = make_set(first)
    # second_set = make_set(second)

    # intersect = first_set.intersection(second_set)
    # print(intersect)

    # if len(intersect) == 0:
    #     print('no intersections!')
    # elif len(intersect) == 1:
    #     i = list(intersect)[0]
    #     sum += char_to_priority(i)
    # else:
    #     print('too many intersections!')


print(sum)
