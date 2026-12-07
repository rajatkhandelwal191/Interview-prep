def find_second_largest(arr: list[int]) -> int | float | None:
    # Track largest and second largest unique numbers in a single pass
    first = second = float("-inf")

    for num in arr:
        if num > first:
            # New largest found; demote old largest to second largest
            second = first
            first = num
        elif first > num > second:
            # Update second largest only if num is strictly less than first (handles duplicates)
            second = num

    return second if second != float("-inf") else None
    # Time Complexity: O(n) -> Single pass through the array of length n without sorting.
    # Space Complexity: O(1) -> Uses only two scalar variables regardless of input size.


print(find_second_largest([10, 5, 20, 8, 20]))  # 10