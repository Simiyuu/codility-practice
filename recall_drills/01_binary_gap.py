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
            if seen_one:            # False (first 1, no gap yet)
            seen_one = True         # first 1 seen
            current_gap = 0         # active 0s = 0
        N >>= 1                     # 10100 (20)

    # PASS 4: N = 20 (10100)
    while 20 > 0:                   # True
        if 20 & 1:                  # last bit 0 -> False
        elif seen_one:              # True
            current_gap += 1        # active 0s = 1
        N >>= 1                     # 1010 (10)

    # PASS 5: N = 10 (1010)
    while 10 > 0:                   # True
        if 10 & 1:                  # last bit 0 -> False
        elif seen_one:              # True
            current_gap += 1        # active 0s = 2
        N >>= 1                     # 101 (5)

    # PASS 6: N = 5 (101)
    while 5 > 0:                     # True
        if 5 & 1:                    # last bit 1 -> True
            if seen_one:             # True (closes gap of 2)
                max_gap = max(0, 2)  # best gap = 2
            seen_one = True          # stays True
            current_gap = 0          # active 0s = 0
        N >>= 1                      # 10 (2)

    # PASS 7: N = 2 (10)
    while 2 > 0:                     # True
        if 2 & 1:                    # last bit 0 -> False
        elif seen_one:               # True 
            current_gap += 1         # active 0s = 1
        N >>= 1                      # 1 (1)

    # PASS 8: N = 1 (1)
    while 1 > 0:                     # True
        if 1 & 1:                    # last bit 1 -> True
            if seen_one:             # True (closes gap of 1)
                max_gap = max(2, 1)  # best_gap = 2
            seen_one = True          # stays True
            current_gap = 0          # active 0s = 0
        N >>= 1                      # 0 (0)

    # EXIT
        while 0 > 0:                 # False -> loop ends
        return max_gap               # returns 2
"""

if __name__ == "__main__":
    cases = [
        (1, 0),                      # 1 (single 1, no gap)
        (5, 1),                      # 101
        (9, 2),                      # 1001
        (15, 0),                     # 1111 (all ones)
        (20, 1),                     # 10100 (trailing zeros ignored)
        (32, 0),                     # 100000 (only trailing zeros)
        (164, 2),                    # 10100100 (traced above)
        (529, 4),                    # 1000010001 (multiple gaps)
        (1041, 5),                   # 10000010001 (multiple gaps)
        (2147483647, 0),             # 2^31 - 1 (31 ones)
        ((1 << 30) + 1, 29),         # 1 + 29 zeros + 1
    ]
    for n, expected in cases:
        actual = solution(n)
        assert actual == expected, f"N={n}: expected {expected}, got {actual}"
    print(f"01_binary_gap OK ({len(cases)} cases)")