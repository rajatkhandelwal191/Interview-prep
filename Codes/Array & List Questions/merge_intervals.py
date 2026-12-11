def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    # Merge Intervals: Combine overlapping [start, end] intervals.
    if not intervals:
        return []

    # Step 1: Sort intervals by their start time so overlapping ones sit next to each other.
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        last_end = merged[-1][1]
        if start <= last_end:
            # Overlap! Extend the end of the last merged interval.
            merged[-1][1] = max(last_end, end)
        else:
            # No overlap -> add as a new separate interval.
            merged.append([start, end])

    return merged
    # Time Complexity: O(n log n) -> Dominated by sorting the intervals.
    # Space Complexity: O(n) -> Output list `merged` stores up to n intervals.


print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # [[1, 6], [8, 10], [15, 18]]
