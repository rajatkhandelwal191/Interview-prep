def binary_search(arr: list[int], target: int) -> int:
    # Classic Binary Search on a SORTED list: repeatedly cut the search space in half.
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid          # Found target!
        elif arr[mid] < target:
            left = mid + 1      # Target must be in the right half
        else:
            right = mid - 1     # Target must be in the left half

    return -1
    # Time Complexity: O(log n) -> Search space halves on every step.
    # Space Complexity: O(1) -> Iterative, no recursion stack.


def find_first_occurrence(arr: list[int], target: int) -> int:
    # Variation: Find the FIRST index of `target` when duplicates exist.
    left, right = 0, len(arr) - 1
    first_idx = -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            first_idx = mid     # Record this match, but keep searching left for an earlier one
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return first_idx


print(binary_search([1, 3, 5, 7, 9], 7))          # 3
print(find_first_occurrence([1, 2, 2, 2, 5], 2))  # 1
