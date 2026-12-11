def max_subarray(arr: list[int]) -> int:
    # Kadane's Algorithm: Find the contiguous subarray with the largest sum.
    # Idea: At each number, decide whether to:
    #   1) Extend the current subarray (`current_sum + num`), OR
    #   2) Start a fresh subarray from `num` (if `current_sum` became negative/smaller).
    current_sum = arr[0]
    best_sum = arr[0]

    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)

    return best_sum
    # Time Complexity: O(n) -> Single pass through the array.
    # Space Complexity: O(1) -> Only two variables (`current_sum`, `best_sum`).


print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6 (from [4, -1, 2, 1])
