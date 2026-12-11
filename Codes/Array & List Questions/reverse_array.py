def reverse_array(arr: list[int]) -> list[int]:
    # Reverse Array: Flips the entire list backwards (e.g. [1, 2, 4, 6] -> [6, 4, 2, 1]).
    # `arr[::-1]` slices from end to start with step -1.
    return arr[::-1]
    # Note: To reverse in-place without creating a new list, use `arr.reverse()`.


print(reverse_array([1, 2, 4, 6]))  # [6, 4, 2, 1]