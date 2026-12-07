def flatten_list(arr: list) -> list:
    # Recursive depth-first traversal to unpack arbitrarily nested lists
    flat = []

    for item in arr:
        if isinstance(item, list):
            # Recursively flatten sublist and extend result
            flat.extend(flatten_list(item))
        else:
            flat.append(item)

    return flat
    # Time Complexity: O(n) -> Every individual non-list element (total n items) is visited once.
    # Space Complexity: O(n + d) -> Output list holds n items; recursion stack uses O(d) where d is max nesting depth.


print(flatten_list([[1, 2], [3, [4, 5]], 6]))  # [1, 2, 3, 4, 5, 6]