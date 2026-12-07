def rotate_right(arr: list[int], k: int) -> list[int]:
    if not arr:
        return arr

    # Handle cases where k is larger than array length
    n = len(arr)
    k = k % n

    # Helper to reverse a subarray in-place between start and end indices
    def reverse(left: int, right: int) -> None:
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1

    # Three-step reversal algorithm:
    reverse(0, n - 1)      # Step 1: Reverse entire array -> [5, 4, 3, 2, 1]
    reverse(0, k - 1)      # Step 2: Reverse first k elements -> [4, 5, 3, 2, 1]
    reverse(k, n - 1)      # Step 3: Reverse remaining n-k elements -> [4, 5, 1, 2, 3]

    return arr
    # Time Complexity: O(n) -> Each element is swapped at most twice across the three reversals.
    # Space Complexity: O(1) -> Rotates in-place without allocating a sliced copy of the list.


print(rotate_right([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]