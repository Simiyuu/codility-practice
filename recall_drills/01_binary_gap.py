# Time: O(log N) | Space: O(1)
def solution(N):
    max_gap = 0
    current_gap = 0
    seen_one = False

    while N > 0:
        if N & 1:
            if seen_one:
                max_gap = max(max_gap, current_gap)
            seen_one = True
            current_gap = 0
        elif seen_one:
            current_gap += 1

        N >>= 1
    
    return max_gap

    