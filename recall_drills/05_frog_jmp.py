# Time: O(1) | Space: O(1)
def solution(X, Y, D):
    distance = Y - X 
    if distance == 0:
        return 0 

    jumps = (distance + D - 1) // D 
    return jumps

"""
def solution(10, 85, 30):                  # X = 10, Y = 85, D = 30 -> 3
    distance = 85 - 10                     # distance 75
    if distance == 0:                      # 75 == 0 -> False (need to jump)

    jumps = (75 + 30 - 1) // 30            # 104 // 30 -> 3 (integer ceil, no floats)
    return jumps                           # 3 (10 + 3 * 30 = 100 >= 85)
"""

"""
def solution(10, 70, 30):                  # X = 10, Y = 70, D = 30 -> 2 (exact landing)
    distance = 70 - 10                     # distance = 60
    if distance == 0:                      # 60 == 0 -> False (need to jump)

    jumps = (60 + 30 - 1) // 30            # 89 // 30 -> 2 (no -1 would give 90 // 30 = 3!)
    return jumps                           # 2 (10 + 2 * 30 = 70, exact!)

"""

if __name__ == "__main__":
    assert solution(10, 85, 30) == 3
    assert solution(10, 10, 30) == 0 
    assert solution(10, 70, 30) == 2
    assert solution(10, 71, 30) == 3
    assert solution(10, 40, 30) == 1
    assert solution(10, 41, 30) == 2
    assert solution(1, 2, 100) == 1
    assert solution(1, 1_000_000_000, 1) == 999_999_999
    assert solution(1, 1_000_000_000, 1_000_000_000) == 1
    assert solution(3, 999_111_321, 7) == 142_730_189
    assert solution(1_000_000_000, 1_000_000_000, 1) == 0
    print("05_frog_jmp OK")

    