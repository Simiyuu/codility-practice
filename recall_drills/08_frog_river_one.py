import random

def solution(X, A):
    if X <= 0 or len(A) < X:
        return -1

    seen = set()

    for time, pos in enumerate(A):
        if 1 <= pos <= X:
            seen.add(pos)
            if len(seen) == X:
                return time 

    return -1

if __name__ == "__main__":
    assert solution(5, [1, 3, 1, 4, 2, 3, 5, 4]) == 6
    assert solution(1, [1]) == 0
    assert solution(5, [1, 2, 3, 4, 4, 3, 2, 1]) == -1
    assert solution(4, [1, 2, 3]) == -1
    assert solution(2, [1, 1, 1, 1]) == -1
    assert solution(3, [3, 2, 3, 2, 1]) == 4
    assert solution(4, [4, 2, 1, 3, 1, 2]) == 3
    assert solution(3, [0, 4, 1, 2, 5, 3]) == 5
    assert solution(3, []) == -1
    assert solution(0, [1, 2, 3]) == -1

    big = list(range(1, 100_001))
    assert solution(100_000, big) == 99_999

    print("All FrogRiverOne tests passed!")
