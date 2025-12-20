# day 2
import math

example_ranges = """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
""".strip()

def num_digits(num):
    return math.floor(math.log10(num)) + 1

def check_repeating(number, digits):
    # this is awful but my better solution wasn't working and it's midnight
    num = str(number)
    sequences = [num[i:i+digits] for i in range(0, len(num), digits)]
    return all(x == sequences[0] for x in sequences)

assert check_repeating(11, 1)
assert check_repeating(22, 1)
assert check_repeating(12341234, 4)
assert check_repeating(123451234512345, 5)

def check_range(rstart, rend):
    # I have attempted the smart way, now let's attempt the lazy way

    print('checking range', rstart, '-', rend)
    start_str = str(rstart)
    start_len = len(start_str)
    end_str = str(rend)
    end_len = len(end_str)

    invalid = set()

    for r in range(rstart, rend + 1):
        # print('r', r)
        # for l in range(0, math.ceil(num_digits(r) / 2)):
        # had a bug here, not actually sure what the difference was here
        # and doubly not sure why this wouldn't contribute towards
        # the answer being lower
        for l in range(0, num_digits(r) - 1):
            # print('l', l)
            # print('checking', r)
            if check_repeating(r, l + 1):
                print('invalid:', r)
                assert rstart <= r <= rend
                invalid.add(r)

        #     upper_digits = str(r)[:l]
        #     digits = upper_digits * (num_digits(r) )
    
    # print('invalid', invalid)
    invalid = sorted(invalid)
    return invalid



def check_range_not_worky(rstart, rend):

    # part 2:
    # this breaks a lot but also not a ton
    # instead of using the number of digits in the start and end
    # we need to check for multiples of digits from 1..number_digits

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


    # take the ceil of the larger of these /2
    # so we check number of digits from 1..num_digits_max
    num_digits_max = math.ceil(max(num_digits(rstart), num_digits(rend)) / 2)

    for repeat_len in range(1, num_digits_max + 1):
        print("checking for repeats which are", repeat_len, "digits long")
        
        # maybe it would have been easier to just loop all of the N
        # digit long sequences at this point, and check they are in the
        # range start to end

        # get the upper num_digits from the start and end
        divisor = 10 ** (num_digits(rstart) - repeat_len)
        range_start = rstart // divisor
        # ignoring this so that I fix the issue of the end being larger
        # than the start
        divisor = 10 ** (num_digits(rend) - repeat_len)
        range_end = rend // divisor

        # print("rstart", rstart, "rend", rend, "divisor", divisor)

        # if range_end > divisor:
        #     print("range end", range_end, "was gt divisor", divisor)
        #     range_end = divisor

        # whatever just going to reorder this range
        # not optimal, dont care

        print('between range', range_start, '-', range_end)

        for check_sequence in range(min(range_start, range_end), max(range_start, range_end) + 1):

            print("checking sequence", check_sequence, "which has len", repeat_len)

            check_digit = check_sequence
            for d in range(repeat_len, num_digits_max + 1, repeat_len):
                check_digit += (10 ** d) * check_sequence
                print("check digit", check_digit)
            
                # not sure if this would work but yolo
                print("checking digit", check_digit)
                if rstart <= check_digit <= rend:
                    print("digit", check_digit, "is invalid")
                    invalid.append(check_digit)


    # if num_digits(rstart) % 2 == 0:
    #     start_div = 10 ** (num_digits(rstart) // 2)
    #     start_check = rstart // start_div
    # else:
    #     # pretty sure the floor and ceil here are not optimal
    #     # but also it works soooo
    #     start_div = 10 ** (math.floor(num_digits(rstart) / 2))
    #     start_check = start_div

    # if num_digits(rend) % 2 == 0:
    #     end_div = 10 ** (num_digits(rend) // 2)
    #     end_check = rend // end_div
    # else:
    #     end_div = 10 ** (math.ceil(num_digits(rend) / 2))
    #     end_check = end_div


    # if there are less than 1000 digits in the lower digits
    # then just check the range between the start and the end

    # but if there are more than 1000 digits between, then
    # you could assume there's a match... but this wouldn't always work

    # check for any number between start_check..end_check
    # where the number is start_check + 10 ** num_digits * start_check

    # print("checking digits between", start_check, "-", end_check)

    # for check_digits in range(start_check, end_check + 1, 1):
    #     mult = 10 ** num_digits(check_digits)
    #     check = check_digits * (mult) + check_digits

    #     # print("sequence", check_digits, "->", check)

    #     if rstart <= check <= rend:
    #         print("digit", check, "is invalid, sequence was", check_digits)
    #         invalid.append(check)

    print('invalid were', invalid)
    invalid = sorted(invalid)
    return invalid

# examples

assert check_range(11,22) == [11, 22]
assert check_range(95,115) == [99, 111]
assert check_range(998,1012) == [999, 1010]
assert check_range(1188511880, 1188511890) == [1188511885]
assert check_range(222220, 222224) == [222222]
assert check_range(1698522, 1698528) == []
assert check_range(446443, 446449) == [446446]
assert check_range(38593856, 38593862) == [38593859]

assert check_range(2121212118,2121212124) == [2121212121]
assert check_range(824824821, 824824827) == [824824824]
assert check_range(565653, 565659) == [565656]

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

assert solve(example_ranges) == 4174379265

print('example passed')

real = "12077-25471,4343258-4520548,53-81,43661-93348,6077-11830,2121124544-2121279534,631383-666113,5204516-5270916,411268-591930,783-1147,7575717634-7575795422,8613757494-8613800013,4-19,573518173-573624458,134794-312366,18345305-18402485,109442-132958,59361146-59451093,1171-2793,736409-927243,27424-41933,93-216,22119318-22282041,2854-4778,318142-398442,9477235089-9477417488,679497-734823,28-49,968753-1053291,267179606-267355722,326-780,1533294120-1533349219"

answer = solve(real)
print('answer', answer)
assert answer < 50793864757 

assert answer == 50793864718