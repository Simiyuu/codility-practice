# Time: O(log N) | Space: O(1)
def solution(N):
    max_gap = 0
    current_gap = 0
    seen_one = False

    while N > 0:
        if N & 1:
            if seen_one: 
                max_gap = max(max_gap, current_gap)
            seen_one = True 
            current_gap = 0
        elif seen_one:
            current_gap += 1
        N >>= 1 

    return max_gap

"""
def solution(164):                  # 164 = 10100100 -> 2
    max_gap = 0                     # best gap = 0
    current_gap = 0                 # active 0s = 0
    seen_one = False                # no 1 seen yet

    # PASS 1: N = 164 (10100100)
    while 164 > 0:                  # True
        if 164 & 1:                 # last bit 0 -> False
        elif seen_one:              # False -> skip 0
        N >>= 1                     # 1010010 (82)

    # PASS 2: N = 82 (1010010)
    while 82 > 0:                   # True
        if 82 & 1:                  # last bit 0 -> False
        elif seen_one:              # False -> skip 0
        N >>= 1                     # 101001 (41)

    # PASS 3: N = 41 (101001)
    while 41 > 0:                   # True
        if 41 & 1:                  # last bit 1 -> True
            if seen_one:            # False (1st 1)
            seen_one = True         # start counting
            current_gap += 1        # active 0s = 0
        N >>= 1                     # 10100 (20)

    # PASS 4: N = 20 (10100)
    while 20 > 0:                   # True
        if 20 & 1:                  # last bit 0 -> False
        elif seen_one:              # True -> count 0
            current_gap += 1        # active 0s = 1
        N >>= 1                     # 1010 (10)

    # PASS 5: N = 10 (1010)
    while 10 > 0:                   # True
        if 10 & 1:                  # last bit 0 -> False
        elif seen_one:              # True -> count 0
            current_gap += 1        # active 0s = 1
        N >>= 1                     # 101 (5)

    # PASS 6: N = 5 (101)
    while 5 > 0:                    # True
        if 5 & 1:                   # last bit 1 -> True
            if seen_one:            # True -> close gap
                max_gap = max(0, 2) # best gap = 2
            seen_one = True         # still True
            current_gap = 0         # reset = 0
        N >>= 1                     # 10 (2)

    # PASS 7: N = 2 (10)
    while 2 > 0:                    # True
        if 2 & 1:                   # last bit 0 -> False
        elif seen_one:              # True -> count 0
            current_gap += 1        # active 0s = 1
        N >>= 1                     # 1 (1)

    # PASS 8: N = 1 (1)
    while 1 > 0:                    # True
        if 1 & 1:                   # last bit 1 -> True
            if seen_one:            # True -> close gap
                max_gap = max(2, 1) # best gap stays 2
            seen_one = True         # still True
            current_gap = 0         # reset = 0
        N >>= 1                     # 0 (0)

    # END: N = 0
    while 0 > 0:                    # False -> stop
    return max_gap                  # return 2
"""

assert solution(164) == 2
assert solution(9) == 2
assert solution(529) == 4
assert solution(20) == 1
assert solution(15) == 0
assert solution(32) == 0
assert solution(1041) == 5
assert solution(1) == 0
assert solution(2147483647) == 0
assert solution(1073741825) == 29
print("OK")
