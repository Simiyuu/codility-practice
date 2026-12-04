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
