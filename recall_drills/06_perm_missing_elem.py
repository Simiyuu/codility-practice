# Time: O(N) | Space: O(1)
def solution(A):
    total = len(A) + 1
    expected_sum = total * (total + 1) // 2
    actual_sum = 0 

    for num in A:
        actual_sum += num 

    return expected_sum - actual_sum 



"""
===============================================================================
CODE-BY-CODE WALKTHROUGH: A = [2, 3, 1, 5] (Expected Output: 4)
Formula Key: total = len(A) + 1 | expected_sum = total * (total + 1) // 2
===============================================================================

# SETUP (Before the loop starts):
total = len(A) + 1                                  # len(A) = 4 -> total = 4 + 1 =5
expected_sum = total * (total + 1) // 2             # 5 * 6 // 2 = 30 // 2 = 15
actual_sum = 0                                      # Sum accumulator starts at 0

# --- PASS 1: num = 2 ---
for num in A:                                       # Reads index 0 -> num = 2
    actual_sum += num                               # 0 + 2 = 2

# --- PASS 2: num = 3 ---                           
for num in A:                                       # Reads index 1 -> num = 3
    actual_sum += num                               # 2 + 3 = 5

# --- PASS 3: num = 1 ---
for num in A:                                       # Reads index 2 -> num = 1
    actual_sum += num                               # 5 + 1 = 6

# --- PASS 4: num = 5 ---
for num in A:                                       # Reads index 3 -> num = 5
    actual_sum += num                               # 6 + 5 = 11

# --- FINAL STEP (After the loop ends): ---
return expected_sum - actual-sum                    # 15 - 11 = 4 (missing element!)
"""

"""
==================================================================================
CODE-BY-CODE WALKTHROUGH #2: A = [4, 2, 5, 3, 6] (Expected Output: 1)
Formula Key: total = len(A) + 1 | expected_sum = total * (total + 1) // 2
==================================================================================

# SETUP (Before the loop starts):
total = len(A) + 1                                   # len(A) = 5 -> total = 5 + 1 = 6
expected_sum = total * (total + 1) // 2              # 6 * 7 // 2 = 42 // 2 = 21
actual_sum = 0                                       # Sum accumulator starts at 0

# --- PASS 1: num = 4 ---
for num in A:                                        # Reads index 0 -> num = 4
    actual_sum += num                                # 0 + 4 = 4

# --- PASS 2: num = 2 ---
for num in A:                                        # Reads index 1 -> num = 2
    actual_sum += num                                # 4 + 2 = 6

# --- PASS 3: num = 5 ---
for num in A:                                        # Reads index 2 -> num = 5
    actual_sum += num                                # 6 + 5 = 11

# --- PASS 4: num = 3 ---
for num in A:                                        # Reads index 3 -> num = 3
    actual_sum += num                                # 11 + 3 = 14

# --- PASS 5: num = 6 ---
for num in A:                                        # Reads index 4 -> num = 4
    actual_sum += num                                # 14 + 6 = 20

# --- FINAL STEP (After the loop ends): ---
return expected_sum - actual_sum                     # 21 - 20 = 1 (missing first element!)

"""

if __name__ == "__main__":
    assert solution([]) == 1
    assert solution([1]) == 2
    assert solution([2]) == 1
    assert solution([2, 3, 1, 5]) == 4
    assert solution([2, 3, 4, 5]) == 1
    assert solution([1, 2, 3, 4]) == 5
    print("06_perm_missing_elem: all tests passed")
