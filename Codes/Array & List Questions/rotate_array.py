def rotate_right(arr: list[int], k: int) -> list[int]:
    # Rotate Right (In-Place): Shift every element to the right by `k` steps.
    # Example: [1, 2, 3, 4, 5] rotated right by 2 -> [4, 5, 1, 2, 3].
    if not arr:
        return arr

    # If k >= len(arr) (e.g. rotating a 5-item list by 7 is the same as rotating by 2),
    # `k % n` gives the effective number of steps.
    n = len(arr)
    k = k % n

    # Helper to reverse part of the list in-place by swapping from both ends inward.
    def reverse(left: int, right: int) -> None:
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1

    # Three-step reversal trick (rotates in-place with O(1) extra memory):
    reverse(0, n - 1)      # Step 1: Reverse the whole list -> [5, 4, 3, 2, 1]
    reverse(0, k - 1)      # Step 2: Reverse first k items  -> [4, 5, 3, 2, 1]
    reverse(k, n - 1)      # Step 3: Reverse the rest       -> [4, 5, 1, 2, 3]

    return arr
    # Time Complexity: O(n) -> Each element is swapped at most twice across the three reversals.
    # Space Complexity: O(1) -> Rotates in-place without allocating a sliced copy of the list.

# here 2 means like rotate  from right sideby 2
print(rotate_right([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]