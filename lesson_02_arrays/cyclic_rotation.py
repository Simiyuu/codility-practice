import random
import time

def cyclic_rotation_oracle(a: list[int], k: int) -> list[int]:
    """
    Reference slice-concatenation oracle: 0(N) time, 0(N) space.
    Uses Python negative slicing to verify the modular index-mapping solution.
    """
    # TODO 1: Guard against an empty list (`if not a: return []`) to prevent ZeroDivisionError.

    # TODO 2: Normalize `k` using `shift = k % len(a)` so rotations larger than `len(a)` wrap cleanly.

    # TODO 3: If `shift == 0`, return a copy of `a` (`a[:]`) since no elements move.

    # TODO 4: Return the rotated list by stitching the last `shift` elements (`a[-shift:]`)
    #         in front of the remaining prefix (`a[:-shift]`).
    if not a:
        return []

    shift = k % len(a)

    if shift == 0:
        return a[:]

    return a[-shift:] + a[:-shift]

def cyclic_rotation_optimal(a: list[int], k: int) ->list[int]:
    """
    Production Codility solution: O(N) time, O(N) space.
    Maps every index `i` directly to its final destination `(i + k) % n` in one pass.
    """
    # TODO 1: Store `n = len(a)` and return `[]` immediately if `n == 0`.

    # TODO 2: Pre-allocate a destination list `rotated = [0] * n` of size `n`.

    # TODO 3: Loop over evert index `i` in `range(n)`.

    # TODO 4: Inside the loop:
    #         a) Compute `new_index = (i + k) % n`.
    #         b) Assign `rotated[new_index] = a[i]`.

    # TODO 5: Return `rotated`.
    n = len(a)
    if n == 0:
        return []
    
    rotated = [0] * n 

    for i in range(n):
        new_index = (i + k) % n 
        rotated[new_index] = a[i]
    
    return rotated

if __name__ == "__main__":
    # 1. Deterministic edge cases (Codility correctness suite)
    assert cyclic_rotation_optimal([3, 8, 9, 7, 6], 3) == [9, 7, 6, 3, 8]        # Standard Codility Example
    assert cyclic_rotation_optimal([0, 0, 0], 1) == [0, 0, 0]                    # All identical elements
    assert cyclic_rotation_optimal([1, 2, 3, 4], 4) == [1, 2, 3, 4]              # Full-cycle rotation (K == N)
    assert cyclic_rotation_optimal([1, 2, 3, 4], 0) == [1, 2, 3, 4]              # Zero rotation (K == 0)
    assert cyclic_rotation_optimal([], 5) == []                                  # Empty list (N == 0 guard)
    assert cyclic_rotation_optimal([5, -1000, 1000], 7) == [1000, 5, -1000]     # K > N with negative/positive bounds

    # 2. Randomized differential stress test (200 trials comparing Optimal vs. Oracle)
    rng = random.Random(42)
    for _ in range(200):
        size = rng.randint(0, 100)
        k_steps = rng.randint(0, 100)
        sample = [rng.randint(-1000, 1000) for _ in range(size)]

        expected = cyclic_rotation_oracle(sample, k_steps)
        actual = cyclic_rotation_optimal(sample, k_steps)
        assert actual == expected, f"Mismatch on a={sample}, k={k_steps}: got {actual}, expected {expected}"

    # 3. Large-scale throughput check (N = 100, 000)
    large_input = [rng.randint(-1000, 1000) for _ in range(100_000)]
    start = time.perf_counter()
    _ = cyclic_rotation_optimal(large_input, 73_421)
    elapsed = time.perf_counter() - start
    assert elapsed < 0.1, f"Too slow for N=100,000: {elapsed:.4f}s"

    print(f"All assertions and 200 differential tests passed! (100k runtime: {elapsed * 1000:.2f} ms)")

"""
==================================================================================================
CODE-BY-CODE WALKTHROUGH: a = [3, 8, 9, 7, 6], k = 3
Expected Output: [9, 7, 6, 3, 8]
==================================================================================================

# SETUP (Before the loop starts):
n = len(a)                                  # Array length n = 5
if n == 0:                                  # False (5 != 0), safe from ZeroDivisionError
    return []
rotated = [0] * n                           # Pre-allocates 5 slots: [0, 0, 0, 0, 0]

# --- PASS 1: i = 0 (Value a[0] = 3) ---
for i in range(n):                          # Enters loop with i = 0
    new_index = (0 + 3) % 5                 # 3 % 5 = 3
    rotated[3] = a[0]                       # Places 3 at index 3 -> [0, 0, 0, 3, 0]

# --- PASS 2: i = 1 (Value a[1] = 8) ---
for i in range(n):                          # New index i = 1
    new_index = (1 + 3) % 5                 # 4 % 5 = 4
    rotated[4] = a[1]                       # Places 8 at index -> [0, 0, 0, 3, 8]

# --- PASS 3: i = 2 (Value a[2] = 9) ---
for i in range(n):                          # New index i = 2
    new_index = (2 + 3) % 5                 # 5 % 5 = 0 (wraps past end back to index 0!)
    rotated[0] = a[2]                       # Places 9 at index 0 -> [9, 0, 0, 3, 8]

# --- PASS 4: i = 3 (Value a[3] = 7) ---
for i in range(n):                          # New index i = 3
    new_index = (3 + 3) % 5                 # 6 % 5 = 1
    rotated[1] = a[3]                       # Places 7 at index 1 -> [9, 7, 0, 3, 8]

# --- PASS 5: i = 4 (Value a[4] = 6)
for i in range(n):                          # Final index i = 4
    new_index = (4 + 3) % 5                 # 7 % 5 = 2
    rotated[2] = a[4]                       # Places 6 at index 2 -> [9, 7, 6, 3, 8]

# LOOP ENDS (All 5 elements mapped directly in 0(N) time):
return rotated                              # Returns [9, 7, 6, 3, 8]
"""
