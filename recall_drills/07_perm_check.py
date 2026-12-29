# Time: O(N) | Space: O(N)
def solution(A):
    n = len(A)
    seen = set()

    for num in A:
        if num < 1 or num > n:
            return 0
        if num in seen:
            return 0
        seen.add(num)

    return 1

"""
=======================================================================================
CODE-BY-CODE WALKTHROUGH A = [4, 1, 3, 2] (Expected Output: 1)
Rule key: permutation iff all values satisfy 1 <= num <= n and are unique
=======================================================================================

# SETUP (Before the loop starts):
n = len(A)                                                  # len(A) = 4 -> n = 4 (valid range: 1..4)
seen = set()                                                # Tracks seen numbers; starts as {}

# ---PASS 1: num = 4 ---
for num in A:                                               # Reads index 0 -> num = 4
    if num < 1 or num > n:                                  # 4 < 1 (False) or 4 > 4 (False) -> skip
    if num in seen:                                         # 4 in {} -> False -> skip
    seen.add(num)                                           # seen becomes {4}

# --- PASS 2: num = 1 ---
for num in A:                                               # Reads index 1 -> num = 1
    if num < 1 or num > n:                                  # 1 < 1 (False) or 1 > 1 (False) -> skip
    if num in seen:                                         # 1 in {4} -> False -> skip
    seen.add(num)                                           # seen becomes {4, 1}

# --- PASS 3: num = 3 ---
for num in A:                                               # Reads index 2 -> num = 3
    if num < 1 or num > n:                                  # 3 < 1 (False) or 3 > 1 (False) -> skip
    if num in seen:                                         # 3 in {4, 1} -> False -> skip
    seen.add(num)                                           # seen becomes {4, 1, 3}

# --- PASS 4: num = 2 ---
for num in A:                                               # Reads index 3 -> num = 2
    if num < 1 or num > n:                                  # 2 < 1 (False) or 2 > 4 (False) -> skip
    if num in seen:                                         # 2 in {4, 1, 3} -> False -> skip
    seen.add(num)                                           # seen becomes {4, 1, 3, 2}

# --- FINAL STEP (After the loop ends): ---
return 1                                                    # All 4 valid & unique -> permutation!
"""

"""
=======================================================================================
CODE-BY-CODE WALKTHROUGH #2: A = [2, 2, 2, 4] (Expect Output: 0)
Sum-trap key: sum(A) = 10 == 1+2+3+4, yet duplicate 2 breaks permutation!
=======================================================================================

# SETUP (Before the loop starts):
n = len(A)                                                  # len(A) = 4 -> n = 4 (valid range: 1..4)
seen = set()                                                # Tracks seen numbers; starts as {}

# --- PASS 1: num = 2 ---
for num in A:                                               # Reads index 0 -> num = 2
    if num < 1 or num > n:                                  # 2 < 1 (False) or 2 > 4 (False) -> skip
    if num in seen:                                         # 2 in {} -> False -> skip
    seen.add(num)                                           # seen becomes {2}

# --- PASS 2: num = 2 ---
for num in A:                                               # Reads index 1 -> num = 2 (duplicate!)
    if num < 1 or num > n:                                  # 2 < 1 (False) or 2 > 4 (False) -> skip
    if num in seen:                                         # 2 in {2} -> True!
        return 0                                            # Early exit -> NOT a permutation!

# --- REMAINING ELEMENTS (indices 2 & 3: 2, 4) NEVER CHECKED ---

# --- FINAL STEP (Loop exited early in Pass 2): ---
# return 1 is never reached -> final output is 0
"""

if __name__ == "__main__":
    assert solution([1]) == 1
    assert solution([2]) == 0
    assert solution([1, 1]) == 0
    assert solution([4, 1, 3, 2]) == 1
    assert solution([4, 1, 3]) == 0
    assert solution([2, 2, 2, 4]) == 0
    assert solution([0, 1, 2]) == 0
    assert solution([1, 2, 1000000000]) == 0
    print("07_perm-check: all tests passed")
