import re

example =\
"""
1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet
"""

def unchar(line):
    # print('line', line)
    # chars = []
    # for char in line:
    #     if ord(char) >= ord('0') and ord(char) <= ord('9'):
    #         chars.append(char)

    #         if len(chars) == 2:
    #             return ''.join(chars)
    # return None
    match = re.match('^[a-z]*([0-9]).*([0-9])[a-z]*$', line)
    if match:
        x = int(match.group(1)) * 10 + int(match.group(2))
        print("found", x)
        return x
    match2 = re.match('^[a-z]*([0-9])[a-z]*$', line)
    if match2:
        print('one number', match2.group(1))
        n = int(match2.group(1))
        n = n * 11
        return n
    return -1

def solve(input):
    sum = 0
    for line in input.strip().splitlines():
        sum += unchar(line)
    print('sum', sum)
    return sum

assert solve(example) == 142

input = open('input.txt').read()
solve(input)