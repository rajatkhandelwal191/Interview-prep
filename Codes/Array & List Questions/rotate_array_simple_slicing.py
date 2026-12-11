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


def reverse_array(arr: list[int]) -> list[int]:
    # Reverse Array: Flips the entire list backwards (e.g. [1, 2, 4, 6] -> [6, 4, 2, 1]).
    # `arr[::-1]` slices from end to start with step -1.
    return arr[::-1]
    # Note: To reverse in-place without creating a new list, use `arr.reverse()`.


print(rotate_right_slicing([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
print(rotate_left_slicing([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
print(reverse_array([1, 2, 4, 6]))               # [6, 4, 2, 1]
