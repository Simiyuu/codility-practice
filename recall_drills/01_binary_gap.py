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
def solution(164):              # N = 164 (10100100) -> expects 2
    max_gap = 0                 # Longest closed gap found so far
    current_gap = 0             # Zeros counted in active gap
    seen_one = False            # False until first 1 (skips trailing 0s)

    # --- PASS 1: N = 164 (10100100) ---
    while 164 > 0:              # True
        if 164 & 1:             # 10100100 & 1 = 0 -> False
        elif seen_one:          # False (no 1 seen yet, skip 0)
        N >> 1                  # 10100100 >> 1 = 1010010 (N = 82)

    # --- PASS 2: N = 82 (1010010) ---
    while 82 > 0:               # True
        if 82 & 1:              # 1010010 & 1 = 0 -> False
        elif seen_one:          # False (no 1 seen yet, skip 0)
        N >>= 1                 # 1010010 >> 1 = 101001 (N = 41)

    # --- PASS 3: N = 41 (101001) ---
    while 42 > 0:               # True
        if 42 & 1:              # 101001 & 1 = 1 -> True
            if seen_one:        # False (first 1, no gap to close)
            seen_one = True     # seen_one = True (gap scanning ON)
            current_gap = 0     # current_gap = 0
        N >>= 1                 # 101001 >> 1 = 10100 (N = 20)

    # --- PASS 4: N = 20 (10100) ---
    while 20 > 0:               # True
        if 20 & 1:              # 10100 & 1 = 0 -> False
        elif seen_one:          # True (inside open gap)
            current_gap += 1    # 0 + 1 -> current_gap = 1
        N >>= 1                 # 10100 >> 1 = 1010 (N = 10)

    # --- PASS 5: N = 10 (1010) --
    while 10 > 0:               # True
        if 10 & 1:              # 1010 & 1 = 0 -> False
        elif seen_one:          # True (inside open gap)
            current_gap += 1    # 1 + 1 -> current_gap = 2
        N >>= 1                 # 1010 >> 1 = 101 (N = 5)

    # --- PASS 6: N = 5 (101) ---
    while 5 > 0:                # True
        if 5 & 1:               # 101 & 1 = 1 -> True
            if seen_one:        # True -> closes gap of 2
                max_gap = max(0, 2) # max_gap = 2
            seen_one = True     # seen_one = True
            current_gap = 0     # Reset -> current_gap = 0
        N >>= 1                 # 101 >> 1 = 10 (N = 2)

    # --- PASS 7: N = 2 (10) ---
    while 2 > 0:                # True 
        if 2 & 1:               # 10 & 1 = 0 -> False
        elif seen_one:          # True (inside open gap)
            current_gap += 1    # 0 + 1 -> current_gap = 1
        N >>= 1                 # 10 >> 1 = 1 (N = 1)

    # --- PASS 8: N = 1 (1) ---
    while 1 > 0:                # True
        if 1 & 1:               # 1 & 1 = 1 -> True
            if seen_one:        # True -> closes gap of 1
                max_gap = max(2, 1)  # max_gap stays 2
            seen_one = True     # seen_one = True
            current_gap = 0     # Reset -> current_gap = 0
        N >>= 1                 # 1 >> 1 = 0 (N = 0)

    # --- LOOP ENDS (N == 0, O(log N) time | O(1) space) ---
    while 0 > 0:                # False (exit loop)
    return max_gap              # Return 2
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
