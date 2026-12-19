def solution(A):
    total_sum = sum(A)

    left_sum = 0
    min_diff = float("inf")

    for num in A[:-1]:
        left_sum += num
        right_sum = total_sum - left_sum
        current_diff = abs(left_sum - right_sum)
        min_diff = min(min_diff, current_diff)

    return int(min_diff)

"""
==================================================================================
CODE-BY-CODE WALKTHROUGH: a = [3, 1, 2, 4, 3] (Expected Output: 1)
Slice Key: a[:-1] = [3, 1, 2, 4] (drops last element 3 so Right is never empty)
           [3 | 1,2,4,3]   [3,1 | 2,4,3]    [3,1,2 | 4,3]   [3,1,2,4 | 3]
==================================================================================

# SETUP (Before the loop starts):
total_sum = sum(A)                                             # 3 + 1 + 2 + 4 + 3 = 13 (computed once)
left_sum = 0                                                   # Running left sum starts at 0
min_diff = float("inf")                                        # Best gap tracker starts at +infinity

# --- PASS 1: num = 3 (Cut P = 1 -> Left: [3] | Right: [1, 2, 4, 3]) ---
for num in A[:-1]:                                             # Enters loop with num = 3 (from slice [3, 1, 2, 4])
    left_sum += num                                            # 0 + 3 = 3
    right_sum = total_sum - left_sum                           # 13 - 3 = 10
    current_diff = abs(left_sum - right_sum)                   # abs(3 - 10) = 7
    min_diff = min(min_diff, current_diff)                     # min(inf, 7) = 7

# --- PASS 2: num = 1 (Cut P = 2 -> Left: [3, 1] | Right: [2, 4, 3]) ---
for num in A[:-1]:                                             # Next item num = 1
    left_sum += num                                            # 3 + 1 = 4
    right_sum = total_sum - left_sum                           # 13 - 4 = 9
    current_diff = abs(left_sum - right_sum)                   # abs(4 - 9) = 5
    min_diff = min(min_diff, current_diff)                     # min(7, 5) = 5 (new best)

# --- PASS 3: num = 2 (Cut P = 3 -> Left: [3, 1, 2] | Right: [4, 3]) ---
for num in A[:-1]:                                             # Next item num = 2
    left_sum += num                                            # 4 + 2 = 6
    right_sum = total_sum - left_sum                           # 13 - 6 = 7
    current_diff = abs(left_sum - right_sum)                   # abs(6 - 7) = 1
    min_diff = min(min_diff, current_diff)                     # min(7, 5) = 5 (new best)

# --- PASS 4: num = 4 (Cut P = 4 -> Left: [3, 1, 2, 4] | Right: [3]) ---
for num in a[:-1]:                                             # Last item in slice: num = 4
    left_sum += num                                            # 6 + 4 = 10
    right_sum = total_sum - left_sum                           # 13 - 10 = 3
    current_diff = abs(left_sum - right_sum)                   # abs(10 - 3) = 7
    min_diff = min(min_diff, current_diff)                     # min(1, 7) = 1 (unchanged)

# RETURN (After the loop ends):
return int(min_diff)
"""

if __name__ == "__main__":
    assert solution([3, 1, 2, 4, 3]) == 1                      # Codility example (cut at P = 3)
    assert solution([-1000, 1000]) == 2000                     # min length N = 2, extreme values
    assert solution([-3, -1, -2, -4, -3]) == 1                 # all negative elements
    assert solution([5, 5]) == 0                               # equal halves (zero diff)
    assert solution([1, 2, 3, 4, 10]) == 0                     # best cut at last valid P = 4
    assert solution([-10, -20, -30, -40, 100]) == 20           # mixed signs (best cut at P = 1)
    