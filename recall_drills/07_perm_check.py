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
