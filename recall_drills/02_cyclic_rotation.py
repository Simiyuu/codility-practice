# Time: O(N) | Space: O(N)
def solution(A, K):
    n = len(A)
    if n == 0:
        return []

    rotated = [0] * n
    for i in range(n):
        new_index = (i + K) % n
        rotated[new_index] = A[i]

    return rotated

"""
def solution([3, 8, 9, 7, 6], 3):             # A = [3, 8, 9, 7, 6], K = 3 -> [9, 7, 6, 3, 8]
    n = len(A)                                # n = 5
    if n == 0:                                # 5 == 0 -> False (safe from % 0)

    rotated = [0] * 5                         # [0, 0, 0, 0, 0]

    for i in range(5):                        # i = 0
        new_index = (0 + 3) % 5               # 3 % 5 -> 3
        rotated[3] = A[0]                     # A[0] = 3 -> [0, 0, 0, 3, 0]

    for i in range(5):                        # i = 1
        new_index = (1 + 3) % 5               # 4 % 5 -> 4
        rotated[4] = A[1]                     # A[1] = 8 -> [0, 0, 0, 3, 8]

    for i in range(5):                        # i = 2
        new_index = (2 + 3) % 5               # 5 % 5 -> 0 (wraps to front)
        rotated[0] = A[2]                     # A[2] = 9 -> [9, 0, 0, 3, 8]

    for i in range(5):                        # i = 3
        new_index = (3 + 3) % 5               # 6 % 5 -> 1
        rotated[1] = A[3]                     # A[3] = 7 -> [9, 7, 0, 3, 8]
    
    for i in range(5):                        # i = 4
        new_index = (4 + 3) % 5               # 7 % 5 -> 2
        rotated[2] = A[4]                     # A[4] = 6 -> [9, 7, 6, 3, 8]

    return rotated                            # [9, 7, 6, 3, 8]
"""

"""
def solution([1, 2, 3, 4], 6):                # A = [1, 2, 3, 4], K = 6 -> [3, 4, 1, 2]
    n = len(A)                                # n = 4
    if n == 0:                                # 4 == 0 -> False (safe from % 0)

    rotated = [0] * 4                         # [0, 0, 0, 0]

    for i in range(4):                        # i = 0
        new_index = (0 + 6) % 4               # 6 % 4 -> 2
        rotated[2] = A[0]                     # A[0] = 1 -> [0, 0, 1, 0]

    for i in range(4):                        # i = 1
        new_index = (1 + 6) % 4               # 7 % 4 -> 3
        rotated[3] = A[1]                     # A[1] = 2 -> [0, 0, 1, 2]

    for i in range(4):                        # i = 2
        new_index = (2 + 6) % 4               # 8 % 4 -> 0
        rotated[0] = A[2]                     # A[2] = 3 -> [3, 0, 1, 2]

    for i in range(4):                        # i = 3
        new_index = (3 + 6) % 4               # 9 % 4 -> 1
        rotated[1] = A[3]                     # A[3] = 4 -> [3, 4, 1, 2]

    return rotated                            # [3, 4, 1, 2]
"""

if __name__ == "__main__":
    assert solution([3, 8, 9, 7, 6], 3) == [9, 7, 6, 3, 8]
    assert solution([3, 8, 9, 7, 6], 8) == [9, 7, 6, 3, 8]
    assert solution([0, 0, 0], 1) == [0, 0, 0]
    assert solution([1, 2, 3, 4], 4) == [1, 2, 3, 4]
    assert solution([1, 2, 3, 4], 0) == [1, 2, 3, 4]
    assert solution([], 5) == []
    assert solution([42], 100) == [42]
    assert solution([-1, -2, -3, -4], 1) == [-4, -1, -2, -3]
    assert solution([1, 2], 3) == [2, 1]
    assert solution([5, -1000, 1000, 0], 99) == [-1000, 1000, 0, 5]
    print("02_cycle_rotation OK")  