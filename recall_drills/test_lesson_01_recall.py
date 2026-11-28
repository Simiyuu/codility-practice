import random
import time
import pytest

def binary_gap_bitwise(n: int):
    """
    0(log N) time, 0(1) space bitwise scan from right to left.
    Ignores trailing zeros until the first '1' bit is encountered.
    """
    # TODO 1: Initialize seen_one = False, current_gap = 0, and max_gap = 0
    seen_one = False
    max_gap = 0
    current_gap = 0
    # TODO 2: Loop while n > 0:
    #   - Check if the rightmost bit is 1 using (n & 1) == 1:
    #       * If seen_one is True, update max_gap = max(max_gap, current_gap)
    #       * Set seen_one = True and reset current_gap = 0
    #   - Else (rightmost bit is 0):
    #       * If seen_one is True, increment current_gap by 1
    #   - Shist n right by 1 bit (n >>= 1)
    while n > 0:
        if (n & 1) == 1:
            if seen_one is True:
                max_gap = max(current_gap, max_gap)
            seen_one = True
            current_gap = 0
        else:
            if seen_one is True:
                current_gap += 1
        n >>= 1
    # TODO 3: Return max_gap
    return max_gap
    

def binary_gap_string(n: int) -> int:
    """
    0(log N) time idiomatic string-splitting implementation used as our oracle.
    """
    # TODO 1: Convert n to binary without '0b' prefix using bin(n)[2:]
    binary_str = bin(n)[2:]            # 74 -> "1001010"
    # TODO 2: Strip outer '0' characters with .strip("0")
    trimmed = binary_str.strip("0")    # "1001010" -> "100101"
    # TODO 3: If the trimmed string is empty, return 0
    if not trimmed:
        return 0
    # TODO 4: Split on "1" and return the maximum length among the zero substrings
    return max(len(gap) for gap in trimmed.split("1")) # ["", "00", "0", ""] -> 2
    

@pytest.mark.parametrize(
    "n, expected",
    [
        (1041, 5),   # 10000010001 -> gaps of 5 and 3
        (32, 0),     # 100000 -> trailing zeros only, no closing 1
        (15, 0),     # 1111 -> all ones, no zeros
        (1, 0),      # 1 -> minimum input
        (529, 4),    # 1000010001 -> multiple gaps, first is larger
        (20, 1),     # 10100 -> valid gap plus trailing zeros 
    ],
)
def test_binary_gap_edge_cases(n: int, expected: int) -> None:
    assert binary_gap_bitwise(n) == expected
    assert binary_gap_string(n) == expected

def test_differential_random_stress()  -> None:
    """Verify bitwise and string implementations agree across 500 random integers."""
    rng = random.Random(42)
    samples = [rng.randint(1, 2_147_483_647) for _ in range(500)]

    t0 = time.perf_counter()
    bitwise_results = [binary_gap_bitwise(x) for x in samples]
    t_bitwise = (time.perf_counter() - t0) * 1000 

    t1 = time.perf_counter()
    string_results = [binary_gap_string(x) for x in samples]
    t_string = (time.perf_counter() - t1) * 1000

    assert bitwise_results == string_results
    print(f"\n500-case stress pass | bitwise: {t_bitwise:.3f} ms | string: {t_string:.3f} ms")


# n = 20 -> binary 10100
# n >>= 1 -> 1010 (10 - rightmost 0 fell off)
# n >>= 1 -> 101 (5 - rightmost 0 fell off)
# n >>= 1 -> 10 (2 - rightmost 1 fell off)
# n >>= 1 -> 1 (1 - rightmost 0 fell off)
# n >>=1 -> 0 ( rightmost 1 fell off, while n > 0 stops!)

"""
===================================================================
CODE-BY-CODE WALKTHROUGH: n = 74 (Binary: 1001010)
===================================================================

# SETUP (Before the loop starts):
seen_one = False          # Gatekeeper is OFF; no '1' wall seen yet
current_gap = 0           # Active zero counter starts at 0
max_gap = 0               # Best closed gap record starts at 0

# --- PASS 1: n = 74 (Binary: 100101[0]) ---
while n > 0:              # True (74 > 0), enter loop
    if (n & 1) == 1:      # False -> rightmost bit [0] & 1 is 0, skip 'if'
    else:                 # Enters else branch because rightmost bit is 0
        if seen_one is True:  # False -> trailing 0 has no '1' on its right, ignore
    n >>= 1               # Drops [0], shifts 1001010 -> 100101 (n = 37)

# --- PASS 2: n = 37 (Binary: 10010[1]) ---
while n > 0:              # True (37 > 0)
    if (n & 1) == 1:      # True -> rightmost bit [1] & 1 is 1, enters 'if' branch
        if seen_one is True:   # False -> first '1' wall found, no gap closed yet
        seen_one = True   # Turns gatekeeper ON; zeros after after this count
        current_gap = 0   # Resets zero counter to 0
    n >>= 1               # Drops [1], shifts 100101 -> 10010 (n = 18)

# --- PASS 3: n = 18 (Binary: 1001[0]) ---
while n > 0:              # True (18 > 0)
    if (n & 1) == 1:      # False -> rightmost bit [0] & 1 is 0
    else:
        if seen_one is True:   # True -> closes the "101" gap (one 0 between two 1s)
            current_gap += 1   # Counts this 0 -> current_gap becomes 1
    n >>= 1               # Drops [0], shifts 10010 -> 1001 (n = 9)

# --- PASS 4: n =9 (Binary: 100[1]) ---
while n > 0:              # True (9 > 0)
    if (n & 1) == 1:      # True -> rightmost bit [1] & 1 is 1, enters 'if branch'
        if seen_one is True:    # True -> closes the "101" gap (one 0 between two 1s)
            max_gap = max(max_gap, current_gap)  # max(0, 1) -> max_gap becomes 1
        seen_one = True   # Keeps gatekeeper ON
        current_gap = 0   # Resets counter to 0 for the next stretch
    n >>= 1               # Drops [1] shifts 1001 -> 100 (n = 4)

# --- PASS 5: n = 4 (Binary: 10[0]) ---
while n > 0:              # True (4 > 0)
    if (n & 1) == 1:      # False -> rightmost bit [0] & 1 is 0
    else:                 # Enters else branch because rightmost bit is 0
        if seen_one is True:   # True -> inside a gap after Pass 4's '1'
            current_gap += 1   # Counts first 0 -> current_gap becomes 1
    n >>= 1               # Drops [0], shifts 100 -> 10 (n = 2)

# --- PASS 6: n =2 (Binary: 1[0]) ---
while n > 0:              # True (2 > 0)
    if (n & 1) == 1:      # False -> rightmost bit [0] & 1 is 0
    else:
        if seen_one is True:   # True -> still inside the gap
            current_gap += 1   # Counts second 0 -> current_gap becomed 2
    n >>=1                # Drops [0], shifts 10 -> 1 (n = 1)

# -- PASS 7: n = 1 (Binary: [1]) ---
while n > 0:              # True (1 > 0)
    if (n & 1) == 1:      # True -> rightmost bit [1] & 1 is 1, enters 'if' branch
        if seen_one is True:   # True -> closes the "1001" gap (two 0s between two 1s)
            max_gap = max(max_gap, current_gap)  # max(1, 2) -> max_gap becomes 2
        seen_one = True   # Keeps gatekeeper ON
        current_gap = 0   # Resets counter to 0
    n >>= 1               # Drops [1], shifts 1 -> 0 (n = 0)

# --- EXIT (Loop finishes): n = 0 ---
while n > 0:              # False (0 is not > 0), exits loop
return max_gap            # Return 2
==================================================================================================
"""