from collections import Counter
import random
import time

def odd_occurrences_oracle(a: list[int]) -> int:
    """
    Reference frequency map oracle: 0(N) time, 0(N) space.
    Uses a hash table to count every value and verify the 0(1)-space XOR solution.
    """
    # TODO 1: Count how many times each integer appears in `a` using `Counter(a)`
    #         and store the result in `counts`.

    # TODO 2. Loop through each `num, count` pair in `counts.items()`.

    # TODO 3. Inside the loop, check if `count` is odd (`count % 2 == 1`).
    #         If it is odd, return `num`.

    # TODO 4. Return -1 as a fallback if no odd count exists.
    counts = Counter(a)

    for num, count in counts.items():
        if count % 2 == 1:
            return num

    return -1
    

def odd_occurrences_optimal(a: list[int]) -> int:
    """
    Production Codility solution: 0(N) time, 0(1) auxiliary space.
    Uses bitwise XOR (^=) so every even pair cancels out to 0, leaving the unpaired integer.
    """
    # TODO 1. Initialize `unpaired = 0` (the XOR identity value).

    # TODO 2. Loop through every integer `num` in `a`.

    # TODO 3. Inside the loop, XOR `unpaired` with `num` using `unpaired ^= num`.abs

    # TODO 4. Return `unpaired`. 
    unpaired = 0

    for num in a:
        unpaired ^= num

    return unpaired
    

if __name__ == "__main__":
    # 1. Deterministic edge cases (Codility correctness suite)
    assert odd_occurrences_optimal([9, 3, 9, 3, 9, 7, 9]) == 7     # Standard Codility example
    assert odd_occurrences_optimal([42]) == 42                     # Minimum length N = 1
    assert odd_occurrences_optimal([5, 5, 5]) == 5                 # Same value appearing 3 (odd) times
    assert odd_occurrences_optimal([1_000_000_000, 1, 1_000_000_000]) == 1   # Upper value bound (10^9)

    # 2. Randomized differential stress test (200 trials comparing Optimal vs. Oracle)
    rng = random.Random(42)
    for _ in range(200):
        num_pairs = rng.randint(0, 50)
        pairs = [rng.randint(1, 1_000_000_000) for _ in range(num_pairs)]
        odd_val = rng.randint(1, 1_000_000_000)
        sample = pairs * 2 + [odd_val]
        rng.shuffle(sample)

        expected = odd_occurrences_oracle(sample)
        actual = odd_occurrences_optimal(sample)
        assert actual == expected, f"Mismatch on {sample}: got {actual}, expected {expected}"

    # 3. Codility N = 999,999 performance gate (<0.1s)
    half = [rng.randint(1, 1_000_000_000) for _ in range(499_999)]
    large_input = half + [777_777_777] + half
    start = time.perf_counter()
    assert odd_occurrences_optimal(large_input) == 777_777_777
    elapsed = time.perf_counter() - start
    assert elapsed < 0.1, f"Too slow for N=999,999: {elapsed:.4f}s"

    print(f"All assertions and 200 differential tests passed! (999,999-item runtime: {elapsed * 1000:.2f} ms)")


"""
========================================================================
CODE-BY-CODE WALKTHROUGH: a = [9, 3, 9, 3, 9, 7, 9] (Expected Output: 7)
Binary Key: 9 = 1001 | 3 = 0011 | 7 = 0011
========================================================================

# SETUP (Before the loop starts):
unpaired = 0                                    # XOR accumulator starts at 0 (Binary: 0000)

# --- PASS 1: num = 9 (Binary: 1001) ---
for num in a:                                   # Reads index 0 -> num = 9
    unpaired ^= num                             # 0000 ^ 1001 = 1001 (Decimal: 9)

# --- PASS 2: num = 3 (Binary: 0011) ---
for num in a:                                   # Reads index 1 -> num = 3
    unpaired ^= num                             # 1001 ^ 0011 = 1010 (Decimal: 10)

# --- PASS 3: num = 9 (Binary: 1001) ---          
for num in a:                                   # Reads index 2 -> second 9 
    unpaired ^= num                             # 1010 ^ 1001 = 0011 (Decimal: 3 -> first 9 cancelled!)

# --- PASS 4: num = 3 (Binary: 0011) ---
for num in a:                                   # Reads index 3 -> second 3
    unpaired ^= num                             # 0011 ^ 0011 = 0000 (Decimal: 0 -> first 3 cancelled!)

# --- PASS 5: num = 9 (Binary: 1001) ---
for num in a:                                   # Reads index 3 -> third 9
    unpaired ^= num                             # 0000 ^ 1001 = 1001 (Decimal: 9)

# --- PASS 6: num = 7 (Binary: 0111) ---
for num in a:                                   # Reads index 4 -> third 9
    unapired ^= num                             # 1001 ^ 0111 = 1110 (Decimal: 14)

# --- PASS 7: num = 9 (Binary: 1001) ---
for num in a:                                   # Reads index 6 -> fourth 9
    unpaired ^= num                             # 1110 ^ 1001 = 0111 (Decimal: 7 -> third 9 cancelled!)

# LOOP ENDS (All 7 elements scanned in 0(N) time and 0(1) space):
return unpaired                                 # Return 7

"""

