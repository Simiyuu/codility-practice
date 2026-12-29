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

"""
def solution(529):                   # 529 = 1000010001
    max_gap = 0                      # Longest closed gap; starts at 0
    current_gap = 0                  # Active zero count; starts at 0
    seen_one = False                 # No '1' bit seen yet

    # --- PASS 1: N = 529 ---
    while N > 0:                     # 529 > 0 -> True
        if N & 1:                    # 529 & 1 = 1 -> True (first '1')
            if seen_one:             # False -> skip max_gap update
            seen_one = True          # First '1' seen -> start tracking 
            current_gap = 0          # Reset active gap to 0
        N >>= 1                      # 529 >> 1 = 264 (100001000)

    # --- PASS 2: N = 264 ---
    while N > 0:                     # 264 > 0 -> True
        if N & 1:                    # 264 & 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 0 + 1 = 1
        N >>= 1                      # 264 >> 1 132 (10000100)

    # --- PASS 3: N = 132 ---
    while N > 0:                     # 132 > 0 -> True
        if N & 1:                    # 132 & 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 1 + 1 = 2
        N >>= 1                      # 132 >> 1 = 66 (1000010)

    # --- PASS 4: N = 66 ---
    while N > 0:                     # 66 > 0 -> True
        if N & 1:                    # 66 & 1 = 0 -> False
        elif seen_one:               # 3 True -> inside a gap
            current_gap += 1         # 2 + 1 = 3
        N >>= 1                      # 66 >> 1 = 33 (100001)

    # --- PASS 5: N = 33 ---
    while N > 0:                     # 33 > 0 -> True
        if N & 1:                    # 33 & 1 = 1 -> True (closes gap 1)
            if seen_one:             # True -> gap closed!
                max_gap = max(0, 3)  # max(0, 3) = 3
            seen_one = True          # Remains True
            current_gap = 0          # Reset active gap to 0
        N >>= 1                      # 33 >> 1 = 16 (10000)

    # --- PASS 6: N = 16 ---
    while N > 0:                     # 16 > 0 -> True
        if N & 1:                    # 16 & 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 0 + 1 = 1
        N >>= 1                      # 16 >> 1 = 8 (1000)

    # --- PASS 7: N = 8 ---
    while N > 0:                     # 8 > 0 -> True
        if N & 1:                    # 8 7 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 1 + 1 = 2
        N >>= 1                      # 8 >> 1 = 4 (100)

    # --- PASS 8: N = 4 ---
    while N > 0:                     # 4 > 0 -> True
        if N & 1:                    # 4 & 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 2 + 1 = 3
        N >>= 1                      # 4 >> 1 = 2 (10)

    # --- PASS 9: N = 2 ---
    while N > 0:                     # 2 > 0 -> True
        if N & 1:                    # 2 & 1 = 0 -> False
        elif seen_one:               # True -> inside a gap
            current_gap += 1         # 3 + 1 = 4
        N >>= 1                      # 2 >> 1 = 1 (1)

    # --- PASS 10: N = 1 ---
    while N > 0:                     # 1 > 0 -> True
        if N & 1:                    # 1 & 1 = 1 -> True (closes gap 2)
            if seen_one:             # True -> gap closed!
                max_gap = max(3, 4)  # max(3, 4) = 4
            seen_one = True          # Remains True
            current_gap = 0          # Reset active gap to 0
        N >>= 1                      # 1 >> 1 = 0 (loop exists!)

    # --- FINAL STEP (After the loop ends): ---
    return max_gap                   # 1 >> 1 = 0 (loop exists!)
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