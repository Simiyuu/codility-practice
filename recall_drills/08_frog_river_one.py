import random

def solution(X, A):
    if X <= 0 or len(A) < X:
        return -1

    seen = set()

    for time, pos in enumerate(A):
        if 1 <= pos <= X:
            seen.add(pos)
            if len(seen) == X:
                return time 

    return -1

"""
==========================================================================
CODE-BY-CODE WALKTHROUGH 1 - X = 5, A = [1, 3, 1, 4, 2, 3, 5, 4]
Rule key: wait until unique values in 1..X fill seen (len(seen) == X)
==========================================================================

# SETUP
if X <= 0 or len(A) < X:                                # 5 <= 0 OR 8 < 5 -> fALSE (keep going)
seen = set()                                            # seen = set()  (0 of 5 positions covered)

# --- PASS 1: time = 0, pos = 1 ---
for time, pos in enumerate(A):                          # time = 0, pos = 1
    if 1 <= pos <= X:                                   # 1 <= 1 <= 5 -> True
        seen.add(pos)                                   # added -> seen = {1} (len=1)
        if len(seen) == X:                              # 1 == 5 -> False

# --- PASS 2: time = 1, pos = 3 ---
for time, pos in enumerate(A):                          # time = 1, pos = 3
    if 1 <= pos <= X:                                   # 1 <= 3 <= 5 -> True
        seen.add(pos)                                   # added -> seen = {1, 3} (len=2)
        if len(seen) == X:                              # 2 == 5 -> False

# --- PASS 3: time = 2, pos = 1 ---
for time, pos in enumerate(A):                          # time = 2, pos = 3
    if 1 <= pos <= X:                                   # 1 <= 1 <= 5 -> True
        seen.add(pos)                                   # duplicate ignored -> seen = {1, 3} (len=2)
        if len(seen) == X:                              # 2 == 5 -> False

# --- PASS 4: time = 3, pos = 4 ---
for time, pos in enumerate(A):                          # time = 3, pos = 1
    if 1 <= pos <= X:                                   # 1 <= 4 <= 5 -> True
        seen.add(pos)                                   # added -> seen = {1, 3, 4} (len=3)
        if len(seen) == X:                              # 3 == 5 -> False

# --- PASS 5: time = 4, pos = 2 ---
for time, pos in enumerate(A):                          # time = 4, pos = 2
    if 1 <= pos <= X:                                   # 1 <= 2 <= 5 -> True
        seen.add(pos)                                   # add -> seen = {1, 2, 3, 4} (len=4)
        if len(seen) == X:                              # 4 == 5 -> False

# --- PASS 6: time = 5, pos = 3 --
for time, pos in enumerate(A):                          # time = 5, pos = 3
    if 1 <= pos <= X:                                   # 1 <= 3 <= 5 -> True
        seen.add(pos)                                   # duplicate ignored -> seen = {1, 2, 3, 4} (len=4)
        if len(seen) == X:                              # 4 == 5 -> False

# --- PASS 7: time = 6, pos = 5 ---
for time, pos in enumerate(A):                          # time = 6, pos = 5
    if 1 <= pos <= X:                                   # 1 <= 5 <= 5 -> True
        seen.add(pos)                                   # added -> seen = {1, 2, 3, 4, 5} (len=5) 
        if len(seen) == X:                              # 5 == 5 -> True
            return time                                 # return 6  (earliest crossing!)

Result: return 6 (index 7 with pos=4 is never reached)
"""

if __name__ == "__main__":
    assert solution(5, [1, 3, 1, 4, 2, 3, 5, 4]) == 6
    assert solution(1, [1]) == 0
    assert solution(5, [1, 2, 3, 4, 4, 3, 2, 1]) == -1
    assert solution(4, [1, 2, 3]) == -1
    assert solution(2, [1, 1, 1, 1]) == -1
    assert solution(3, [3, 2, 3, 2, 1]) == 4
    assert solution(4, [4, 2, 1, 3, 1, 2]) == 3
    assert solution(3, [0, 4, 1, 2, 5, 3]) == 5
    assert solution(3, []) == -1
    assert solution(0, [1, 2, 3]) == -1

    big = list(range(1, 100_001))
    assert solution(100_000, big) == 99_999

    print("All FrogRiverOne tests passed!")
