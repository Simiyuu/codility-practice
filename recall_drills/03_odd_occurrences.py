# Time: O(N) | Space: O(1)
def solution(A):
    unpaired = 0

    for num in A:
        unpaired ^= num

    return unpaired

    