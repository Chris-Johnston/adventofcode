# day 2
import math

example_ranges = """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
""".strip()

def num_digits(num):
    return math.floor(math.log10(num)) + 1

def check_range(rstart, rend):
    invalid = []
    print("checking range", rstart, "-", rend)

    # some example
    # 11-22
    # so my approach will be to count the number of digits in the range
    # so 11 has 2 digits
    # and then for the left side I divide by 10
    # and the right I modulo by 10

    # easier one
    # 222220 - 222224 
    # log10(222220) = 5.3
    #  math.floor(math.log10(222220))

    # there will probably be a smarter way to check these ranges...
    # oh just check if the / 10 value is within the start and end range

    # handle this later, I think for something like 998 I will need to just
    # jump to the ceil next multiple of 2 power of 10, so 1000
    # and check that this is not larger than the end

    # and then for the end, I would also need to do the same but in the opposite
    # direction, floor
    # assert num_digits(rstart) % 2 == 0
    # assert num_digits(rend) % 2 == 0


    if num_digits(rstart) % 2 == 0:
        start_div = 10 ** (num_digits(rstart) // 2)
        start_check = rstart // start_div
    else:
        # pretty sure the floor and ceil here are not optimal
        # but also it works soooo
        start_div = 10 ** (math.floor(num_digits(rstart) / 2))
        start_check = start_div

    if num_digits(rend) % 2 == 0:
        end_div = 10 ** (num_digits(rend) // 2)
        end_check = rend // end_div
    else:
        end_div = 10 ** (math.ceil(num_digits(rend) / 2))
        end_check = end_div


    # if there are less than 1000 digits in the lower digits
    # then just check the range between the start and the end

    # but if there are more than 1000 digits between, then
    # you could assume there's a match... but this wouldn't always work

    # check for any number between start_check..end_check
    # where the number is start_check + 10 ** num_digits * start_check

    print("checking digits between", start_check, "-", end_check)

    for check_digits in range(start_check, end_check + 1, 1):
        mult = 10 ** num_digits(check_digits)
        check = check_digits * (mult) + check_digits

        # print("sequence", check_digits, "->", check)

        if rstart <= check <= rend:
            print("digit", check, "is invalid, sequence was", check_digits)
            invalid.append(check)

    return invalid

# examples

assert check_range(11,22) == [11, 22]
assert check_range(95,115) == [99]
assert check_range(998,1012) == [1010]
assert check_range(1188511880, 1188511890) == [1188511885]
assert check_range(222220, 222224) == [222222]
assert check_range(1698522, 1698528) == []
assert check_range(446443, 446449) == [446446]
assert check_range(38593856, 38593862) == [38593859]

assert check_range(2121212118,2121212124) == []
assert check_range(824824821, 824824827) == []
assert check_range(565653, 565659) == []

def solve(ranges):
    answer = 0

    for r in ranges.split(","):
        print("r:", r)
        rstart, rend = r.split("-")
        rstart = int(rstart)
        rend = int(rend)

        print("rstart", rstart, "rend", rend)
        invalid = check_range(rstart, rend)
        invalid_sum = sum(invalid)
        print("adding:", invalid, "sum:", invalid_sum)
        answer += invalid_sum
    
    print("ANSWER:", answer)
    return answer

assert solve(example_ranges) == 1227775554

print('example passed')

real = "12077-25471,4343258-4520548,53-81,43661-93348,6077-11830,2121124544-2121279534,631383-666113,5204516-5270916,411268-591930,783-1147,7575717634-7575795422,8613757494-8613800013,4-19,573518173-573624458,134794-312366,18345305-18402485,109442-132958,59361146-59451093,1171-2793,736409-927243,27424-41933,93-216,22119318-22282041,2854-4778,318142-398442,9477235089-9477417488,679497-734823,28-49,968753-1053291,267179606-267355722,326-780,1533294120-1533349219"

answer = solve(real)
assert answer == 40214376723 # first try!!

