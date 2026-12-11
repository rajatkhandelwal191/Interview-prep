def two_sum(arr: list[int], target: int) -> list[int]:
    # Two Sum problem: Given an array of integers and a target,
    # return the indices of the two numbers that add up to `target`.
    #
    # `seen` is a hash map storing {number: index} for numbers we've already visited.
    seen = {}

    # `enumerate(arr)` gives BOTH the index `i` and the value `num` on each loop step
    # (e.g., for [2, 7, 11], it yields (0, 2), then (1, 7), then (2, 11))
    # so we don't need `range(len(arr))` and `arr[i]`.
    for i, num in enumerate(arr):
        # `complement` is the number we need to pair with `num` to reach `target` (num + complement == target).
        complement = target - num
        # If we've already seen `complement` earlier in the array, we found our pair!
        if complement in seen:
            return [seen[complement], i]
        # Otherwise, store `num` and its index `i` so a future number can pair with it.
        # (We store it *after* checking so a number doesn't pair with itself.)
        seen[num] = i

    return []
    # Time Complexity: O(n) -> Single pass over the list; dictionary lookups are O(1) average.
    # Space Complexity: O(n) -> Stores up to n elements in the hash map in the worst case.


print(two_sum([2, 7, 11, 15], 9))  # [0, 1]