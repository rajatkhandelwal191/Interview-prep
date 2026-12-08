def three_sum(arr: list[int]) -> list[list[int]]:
    # Three Sum problem: Given an array of integers, find all unique triplets [a, b, c]
    # such that a + b + c == 0.
    #
    # Sort the array first so we can use the two-pointer technique and easily skip duplicates.
    arr.sort()
    result = []

    for i in range(len(arr) - 2):
        # Skip duplicate values for the first element so we don't repeat the same triplet.
        if i > 0 and arr[i] == arr[i - 1]:
            continue

        # Use two pointers (`left` and `right`) to find two numbers that sum to `-arr[i]`.
        left, right = i + 1, len(arr) - 1
        while left < right:
            total = arr[i] + arr[left] + arr[right]
            if total < 0:
                left += 1   # Sum is too small; move `left` right to increase it.
            elif total > 0:
                right -= 1  # Sum is too large; move `right` left to decrease it.
            else:
                result.append([arr[i], arr[left], arr[right]])
                # Skip duplicate values for `left` and `right` before moving inward.
                while left < right and arr[left] == arr[left + 1]:
                    left += 1
                while left < right and arr[right] == arr[right - 1]:
                    right -= 1
                left += 1
                right -= 1

    return result
    # Time Complexity: O(n^2) -> Sorting is O(n log n); outer loop + two-pointer scan is O(n^2).
    # Space Complexity: O(1) extra space (excluding the output list and sorting).


print(three_sum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
