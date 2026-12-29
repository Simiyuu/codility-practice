# Time: O(N) | Space: O(1)
def solution(A):
    unpaired = 0

    for num in A:
        unpaired ^= num

    return unpaired

"""
==========================================================================
CODE-BY-CODE WALKTHROUGH: A = [9, 3, 9, 3, 9, 7, 9] (Expected Output: 7)
Binary Key: 9 = 1001 | 3 = 0011 | 7 = 0111
==========================================================================

# SETUP (Before the loop starts):
unpaired = 0                                     # XOR accumulator starts at 0 (Binary: 0000)

# --- PASS 1: num = 9 (Binary: 1001) ---
for num in A:                                    # Reads index 0 -> num = 9
    unpaired ^= num                              # 0000 ^ 1001 = 1001 (Decimal: 9)

# --- PASS 2: num = 3 (Binary: 0011) ---
for num in A:                                    # Reads index 1 -> num = 3
    unpaired ^= num                              # 1001 ^ 0011 = 1010 (Decimal: 10)

# --- PASS 3: num = 9 (Binary: 1001) ---
for num in A:                                    # Reads index 2 -> second 9
    unpaired ^= num                              # 1010 ^ 1001 = 0011 (Decimal: 3 -> first 9s cancelled!)

# --- PASS 4: num = 3 (Binary: 0011) ---
for num in A:                                    # Reads index 3 -> second 3
    unpaired ^= num                              # 0011 ^ 0011 = 0000 (Decimal: 0 -> pair of 3s cancelled!)

# --- PASS 5: num = 9 (Binary: 1001) ---
for num in A:                                    # Reads index 4 -> third 9
    unpaired ^= num                              # 0000 ^ 1001 = 1001 (Decimal: 9)

# --- PASS 6: num = 7 (Binary: 0111) ---
for num in A:                                    # Reads index 5 -> num = 7
    unpaired ^= num                              # 1001 ^ 0111 = 1110 (Decimal: 14)

# --- PASS 7: num = 9 (Binary: 1001) ---
for num in A:                                    # Reads index 6 -> fourth 9
    unpaired ^= num                              # 1110 ^ 1001 = 0111 (Decimal: 7 -> second 9s cancelled!)

# RETURN (After the loop ends):
return unpaired                                  # Returns 7 (0111) - the only unpaired element left
"""

"""
==============================================================================
CODE-BY-CODE WALKTHROUGH #2: A = [5, 2, 5, 2, 5] (Expected Output: 5)
Binary Key: 5 = 0101 | 2 = 0010
==============================================================================

# SETUP (Before the loop starts):
unpaired = 0                                     # XOR accumulator starts at 0 (Binary: 0000)

# --- PASS 1: num = 5 (Binary: 0101) ---
for num in A:                                    # Reads index 0 -> num = 5
    unpaired ^= num                              # 0000 ^ 0101 = 0101 (Decimal: 5)

# --- PASS 2: num = 2 (Binary: 0010) ---
for num in A:                                    # Reads index 1 -> num = 2
    unpaired ^= num                              # 0101 ^ 0010 = 0111 (Decimal: 7)

# --- PASS 3: num = 5 (Binary: 0101) ---
for num in A:                                    # Reads index 2 -> num = 5
    unpaired ^= num                              # 0111 ^ 0101 = 0010 (Decimal: 2 -> first 5s cancelled!)

# --- PASS 4: num = 2 (Binary: 0010) ---
for num in A:                                    # Reads index 3 -> num = 2
    unpaired ^= num                              # 0010 ^ 0010 = 0000 (Decimal: 0 -> 2s cancelled!)

# --- PASS 5: num = 5 (Binary: 0101) ---
for num in A:                                    # Reads index 4 -> third 5
    unpaired ^= num                              # 0000 ^ 0101 = 0101 (Decimal: 5 -> odd 5 remains!)

# --- FINAL STEP (After the loop ends): ---
return unpaired                                  # Returns 5

"""

if __name__ == "__main__":
    assert solution([9, 3, 9, 3, 9, 7, 9]) == 7         # Codility example (4x 9 cancels in 2 pairs)
    assert solution([42]) == 42                         # single element
    assert solution([1, 1, 2, 2, 3]) == 3               # unpaired element at the end
    assert solution([1000000000, 7, 1000000000]) == 7   # max value boundary (10^9)
    assert solution([5, 5, 5]) == 5                     # odd count of same value (1 pair cancels, 1 remains)
    print("03_odd_occurrences OK")

    