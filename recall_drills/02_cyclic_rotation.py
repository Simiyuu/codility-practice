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
    