def flatten_list(arr: list) -> list:
    # Flatten Nested List: Convert a list with arbitrary levels of nested sublists
    # (e.g. [[1, 2], [3, [4, 5]], 6]) into a single 1D list ([1, 2, 3, 4, 5, 6]).
    flat = []

    for item in arr:
        if isinstance(item, list):
            # `item` is itself a list, so recursively flatten it first, then use `extend`
            # to add all of its unpacked elements into `flat` (instead of `append`, which would keep it nested).
            flat.extend(flatten_list(item))
        else:
            # `item` is a single non-list value (base case), so add it directly to `flat`.
            flat.append(item)

    return flat
    # Time Complexity: O(n) -> Every individual non-list element (total n items) is visited once.
    # Space Complexity: O(n + d) -> Output list holds n items; recursion stack uses O(d) where d is max nesting depth.


print(flatten_list([[1, 2], [3, [4, 5]], 6]))  # [1, 2, 3, 4, 5, 6]