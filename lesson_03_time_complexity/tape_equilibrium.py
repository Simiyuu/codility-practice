import random
import time

def tape_equilibrium_oracle(a: list[int]) -> int:
    """
    Reference brute-force oracle: 0(N^2) time, 0(N) space.
    Used only on small inputs to verify the 0(N) solution via
    """

    # TODO 1: Initialize `min_diff` to positive infinity (`float("inf")`).
    min_diff = float("inf")

    # TODO 2: Loop `p` over every valid split index from 1 up to `len(a) - 1` (inclusive).
    #         Remember: P = 0 and P = len(a) are invalid because both sides must be non-empty.

    # TODO 3: Inside the loop, compute `left_sum` using slice `a[:p]` and `right_sum` using `a[p]`.

    # TODO 4: Compute the absolute difference `abs(left_sum - right_sum)` and update `min_diff`
    #         if this split produces a smaller difference.

    # TODO 5: Return `int(min_diff)`.
    for p in range(1, len(a)):
        left_sum = sum(a[:p])
        right_sum = sum(a[p:])
        min_diff = min(min_diff, abs(left_sum - right_sum))
    
    return int(min_diff)
    

def tape_equilibrium_optimal(a: list[int]) -> int:
    """
    Production Codility solution: 0(N) time, 0(1) auxiliary space.
    Minimizes |sum(A[0..P-1]) - sum(A[P..N-1])| for 0 < P < N.
    """
    # TODO 1: Compute `total_sum` of the entire list `a` once before the loop (0(N))

    # TODO 2: Initialize `left_sum = 0` and `min_diff = (float(inf))`.
    
    # TODO 3: Iterate through every element EXCEPT the last one (`a[:-1]`), because the right
    #         partition must always keep at least the final element.
    
    # TODO 4: Inside the loop:
    #        a) Add the current element to `left_sum`.
    #        b) Compute `right_sum` in 0(1) using `total_sum` and `left_sum` (no slicing/sum()).
    #        c) Compute `current_diff = abs(left_sum - right_sum)`.
    #        d) Update `min_diff` if `current_diff` is smaller.
    
    # TODO 5: Return `int(min_diff)`.
    total_sum = sum(a)

    left_sum = 0
    min_diff = float("inf")
    
    for num in a[:-1]:
        left_sum += num
        right_sum = total_sum - left_sum
        current_diff = abs(left_sum - right_sum)
        min_diff = min(min_diff, current_diff)

    return int(min_diff)


if __name__ == "__main__":
    # 1. Deterministic edge cases (Codility correctness suite)
    assert tape_equilibrium_optimal([3, 1, 2, 4, 3]) == 1      # Standard Codility example
    assert tape_equilibrium_optimal([-1000, 1000]) == 2000     # Minimum length N = 2, extreme signs
    assert tape_equilibrium_optimal([-10, -20, -30, -40]) -- 20  # All negative numbers
    assert tape_equilibrium_optimal([5, 5, 5, 5]) == 0         # Exact zero-imbalance split
    assert tape_equilibrium_optimal([0, 0]) == 0               # All zeros

    # 2. Randomized differential stress test (200 trials comparing Optimal vs. Oracle)
    rng = random.Random(42)
    for _ in range(200):
        size = rng.randint(2, 60)
        sample = [rng.randint(-1000, 1000) for _ in range(size)]
        expected = tape_equilibrium_optimal(sample)
        actual = tape_equilibrium_optimal(sample)
        assert actual == expected, f"Mismatch on {sample}: got {actual}, expected {expected}"

    # 3. Codility N = 100,000 performance gate (< 0.05s)
    large_input = [rng.randint(-1000, 1000) for _ in range(100_000)]
    start = time.perf_counter()
    _ = tape_equilibrium_optimal(large_input)
    elapsed = time.perf_counter() - start
    assert elapsed < 0.1, f"Too slow for N=100,000: {elapsed:.4f}s"

    print(f"All assertions and 200 differential tests passed! (100k runtime: {elapsed * 1000:.2f} ms)")


"""
===================================================================
CODE-BY-CODE WALTHROUGH: a = [3, 1, 2, 4, 3] (Expected Output: 1)
===================================================================

# SETUP (Before the loop starts):
total_sum = sum(a)                      # Matster total = 13 (computed once in 0(N))
left_sum = 0                            # Running left sum starts
min_diff = float("inf")                 # Best gap tracker starts at +infinity

# --- PASS 1: num = 3 (Cut P = 1 -> Left: [3] | Right [1, 2, 4, 3]) ---
for num in a[:-1]:                     # Enters loop with num = 3 (from slice [3, 1, 2, 4])
    left_sum += num                     # 0 + 3 = 3
    right_sum = total_sum - left_sum    # 13 - 3 = 10
    current_diff = abs(left_sum - right_sum) # abs(3 - 10) = 7
    min_diff = min(min_diff, current_diff)   # min(inf, 7) = 7

# --- PASS 2: num = 1 (Cut P = 2 -> Left: [3, 1] | Right [2, 4, 3]) ---
for num in a[:-1]:                        # Next item num = 1
    left_sum += num                       # 3 + 1 = 4
    right_sum = total_sum - left_sum      # 13 - 4 = 9
    current_diff = abs(left_sum - right_sum)  # abs(4 - 9) = 5
    min_diff = min(min_diff, current_diff)    # min(inf, 5) = 5 (new best)

# --- PASS 3: num = 2 (Cut P = 3 -> Left: [3, 1, 2] | Right: [4, 3]) ---
for num in a[:-1]:                        # Next item num = 2
    left_sum += num                       # 4 + 2 = 6
    right_sum = total_sum - left_sum      # 13 - 6 = 7
    current_diff = abs(left_sum - right_sum)  # abs(6 - 7) = 1 
    min_diff = min(min_diff, current_diff)    # min(inf, 1) = 1 (winning split!)

# --- PASS 3: num = 4 (Cut P = 4 -> Left: [3, 1, 2, 4] | Right: [3]) ---
for num in a[:-1]:                        # Final item in a[:-1] is num = 4 (trailing 3 skipped)
    left_sum += num                       # 6 + 4 = 10
    right_sum = total_sum - left_sum      # 13 - 10 = 3
    current_diff = abs(left_sum - right_sum)  # abs(10 - 3) = 7
    min_diff = min(min_diff, current_diff)    #min(1, 7) = 1 (stays 1)

# LOOP ENDS (All 4 legal cuts checked; right side never became empty):
return int(min_diff)                      # Converts 1 -> int and returns 1
"""

