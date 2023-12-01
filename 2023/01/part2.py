import re

example =\
"""
two1nine
eightwothree
abcone2threexyz
xtwone3four
4nineeightseven2
zoneight234
7pqrstsixteen
"""

number_words = [
    'zero', # no zero in the example lets see if this backfires
    'one',
    'two',
    'three',
    'four',
    'five',
    'six',
    'seven',
    'eight',
    'nine'
]

number_digits = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
]

digits = [

]

def parse_digit(digit_str):
    if digit_str in number_words:
        return number_words.index(digit_str)
    return number_digits.index(digit_str)

def find_left(input):
    min_index = len(input)
    min_match = ''

    digits = [number_digits, number_words]
    for s in digits:
        for d in s:
            idx = input.find(d)
            if idx != -1 and idx < min_index:
                min_match = d
                min_index = idx
    print('matched', min_match, 'at idx', idx)
    return parse_digit(min_match)

def find_right(input):
    max_index = -1
    max_match = ''

    digits = [number_digits, number_words]
    for s in digits:
        for d in s:
            idx = input.rfind(d)
            if idx != -1 and idx > max_index:
                max_match = d
                max_index = idx
    print('matched', max_match, 'at idx', idx)
    return parse_digit(max_match)


def unchar(line):

    return find_left(line) * 10 + find_right(line)
    # print('line', line)
    # chars = []
    # for char in line:
    #     if ord(char) >= ord('0') and ord(char) <= ord('9'):
    #         chars.append(char)

    #         if len(chars) == 2:
    #             return ''.join(chars)
    # return None
    # match = re.match('^[a-z]*([0-9]).*([0-9])[a-z]*$', line)
    # if match:
    #     x = int(match.group(1)) * 10 + int(match.group(2))
    #     print("found", x)
    #     return x
    # match2 = re.match('^[a-z]*([0-9])[a-z]*$', line)
    # if match2:
    #     print('one number', match2.group(1))
    #     n = int(match2.group(1))
    #     n = n * 11
    #     return n
    # return -1

def solve(input):
    sum = 0
    for line in input.strip().splitlines():
        sum += unchar(line)
    print('sum', sum)
    return sum

assert solve(example) == 281

input = open('input.txt').read()
solve(input)