def rotate_right_slicing(arr: list[int], k: int) -> list[int]:
    # Simple Python Slicing approach for Rotate Right:
    # Take the last `k` elements (`arr[-k:]`) and put them in front of the rest (`arr[:-k]`).
    if not arr:
        return arr

    k = k % len(arr)
    if k == 0:
        return arr

    return arr[-k:] + arr[:-k]
    # Time Complexity: O(n) -> Slicing and concatenating copies n elements.
    # Space Complexity: O(n) -> Creates a new list of size n.


def rotate_left_slicing(arr: list[int], k: int) -> list[int]:
    # Simple Python Slicing approach for Rotate Left:
    # Take everything from index `k` onward (`arr[k:]`) and put the first `k` elements (`arr[:k]`) at the end.
    if not arr:
        return arr

    k = k % len(arr)
    if k == 0:
        return arr

    return arr[k:] + arr[:k]
    # Time Complexity: O(n) -> Slicing and concatenating copies n elements.
    # Space Complexity: O(n) -> Creates a new list of size n.


print(rotate_right_slicing([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
print(rotate_left_slicing([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
