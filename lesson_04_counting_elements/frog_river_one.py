import random 
import time

def frog_river_one_oracle(x: int, a: list[int]) -> int:
    """
    Reference subset-verification oracle: 0(N * X) time, 0(X) space.
    Builds the full target set {1..X} and checks subset membership on every second.
    """
    # TODO 1: Build a set `required` containing every target position from 1 through `x`
    #         using `set(range(1, x + 1))`, and initialize an empty set `seen = set()`. 

    # TODO 2: Loop over both index `second` and value `pos` in `enumerate(a)`.abs

    # TODO 3: Inside the loop:
    #         a) Record the fallen leaf with `seen.add(pos)`.
    #         b) Check if all target positions are covered using `if required,issubset(seen):`
    #            and return `second` immediately.

    # TODO 4: If the loop ends without covering 1..x, return `-1`.
    required = set(range(1, x + 1))
    seen = set()

    for second, pos in enumerate(a):
        seen.add(pos)
        if required.issubset(seen):
            return second
        
    return -1

def frog_river_one_optimal(x: int, a: list[int]) -> int:
    """
    Production Codility solution: 0(N) time, 0(X) space.
    Tracks unique valid positions in a set and checks `len(covered) == x` in 0(1) per step.
    """
    # TODO 1: Initialize an empty set `covered = set()` to track unique covered river positions.

    # TODO 2: Loop through each `(second, pos)` pair using `enumerate(a)`.
    
    # TODO 3: Inside the loop:
    #         a) Guard that `pos` is within the valid river span (`if 1 <= pos <= x:`).
    #         b) Add `pos` into `covered` (`covered.add(pos)`).
    #         c) Check `if len(covered) == x:` and return `second` immediately. 

    # TODO 4: If the loop finishes without `len(covered)` reaching `x`, return `-1`.
    covered = set()

    for second, pos in enumerate(a):
        if 1 <= pos <= x:
            covered.add(pos)
            if len(covered) == x:
                return second

    return -1

if __name__ == "__main__":
    # 1. Deterministic edge cases (Codility correctness suite)
    assert frog_river_one_optimal(5, [1, 3, 1, 4, 2, 3, 5, 4]) == 6  # Standard Codility example
    assert frog_river_one_optimal(1, [1]) == 0                       # Minimum case: X = 1, N = 1
    assert frog_river_one_optimal(3, [1, 2, 1, 2]) == -1             # Missing position 3 (never crosses)
    assert frog_river_one_optimal(5, [1, 2, 3]) == -1                # Fewer leaves than X (N < X)
    assert frog_river_one_optimal(3, [3, 3, 2, 2, 1, 1]) == 4        # Reverse order with duplicates

    # 2. Randomized differential stress test (200 trials comparing Optimal vs. Oracle)
    rng = random.Random(42)
    for _ in range(200):
        x_val = rng.randint(1, 25)
        n_val = rng.randint(1, 60)
        sample = [rng.randint(1, x_val) for _ in range(n_val)]

        expected = frog_river_one_oracle(x_val, sample)
        actual = frog_river_one_optimal(x_val, sample)
        assert actual == expected, f"Mismatch on x={x_val}, a={sample}: got {actual}, expected {expected}"
    
    # 3. Codility N = 100,000, X = 100,000 performance gate (< 0.1s)
    large_input = list(range(1, 100_001))
    rng.shuffle(large_input)
    start = time.perf_counter()
    result = frog_river_one_optimal(100_000, large_input)
    elapsed = time.perf_counter() - start
    assert result == 99_999
    assert elapsed < 0.1, f"Too slow for N=100,000: {elapsed:.4f}s"

    print(f"All assertions and 200 differential tests passed! (100k runtime: {elapsed * 1000:.2f} ms)")

"""
=======================================================================================
PASS-BY-PASS CODE WALKTHROUGH: frog_river_one_optimal(x=5, a=[1, 3, 1, 4, 2, 3, 5, 4])
=======================================================================================
Goal: Find the earliest second (index) when every position 1..5 has at least one leaf.

Initial State:
   x = 5
   covered = set()  # Tracks unique valid river positions covered so far

--- PASS 1: second = 0, pos = 1 ---
   1. Guard check: 1 <= 1 <= 5 -> True
   2. covered.add(1) -> covered becomes {1}
   3. len(covered) == 1 (target is 5) -> continue

--- PASS 2: second = 1, pos = 3 ---
   1. Guard check: 1 <= 3 <= 5 -> True
   2. covered.add(3) -> covered becomes {1, 3}
   3. len(covered) ==  2 (target is 5) -> continue

--- PASS 3: second = 2, pos = 1 (Duplicate leaf) ---
   1. Guard check: 1 <= 1 <= 5 -> True
   2. covered.add(1) -> 1 is already in set; covered stays {1, 3}
   3. len(covered) == 2 (target is 5) -> continue

--- PASS 4: second = 3, pos = 4 ---
   1. Guard check: 1 <= 4 <= 5 -> True
   2. covered.add(4) -> covered becomes {1, 3, 4}
   3. len(covered) == 4 (target is 5) -> continue

--- PASS 5: second = 4, pos = 2 ---
   1. Guard check: 1 <= 2 <= 5 -> True
   2. covered.add(2) -> covered becomes {1, 2, 3, 4}
   3. len(covered) == 4 (target is 5) -> continue

--- PASS 6: second = 5, pos = 3 (Duplicate leaf) ---
   1. Guard check: 1 <= 3 <= 5 -> True
   2. covered.add(3) -> 3 is already in set; covered stays {1, 2, 3, 4}
   3. len(covered) == 4 (target is 5) -> continue

--- PASS 7: second = 6, pos = 5 (Bridge complete) ---
   1. Guard check: 1 <= 5 <= 5 -> True
   2. covered.add(5) -> covered becomes {1, 2, 3, 4, 5}
   3. len(covered) == 5 == x -> True!
   4. Immediately return second = 6 (Pass 8 at second = 7 is never reached).

Complexity & Edge-Case Summary:
  - Time Complexity: O(N) - single pass over `a`; set `.add()` and `len()` run in 0(1).
  - Space Complexity: O(X) - `covered` holds at most `x` distinct integers.
  - Impossible Crossing: If `N < X` or any position in 1..X never receives a leaf,
    the loop exists without `len(covered) == x` and returns -1
================================================================================================================================
"""