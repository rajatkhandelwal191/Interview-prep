def flatten_list(arr: list) -> list:
    # Goal: Turn a list with lists inside it (like [[1, 2], [3, [4, 5]], 6])
    # into one simple flat list: [1, 2, 3, 4, 5, 6].
    # Create an empty list to store the final flattened numbers/items in order.
    flat = []

    # Loop through each element in `arr` one by one (it could be a number OR another list).
    for item in arr:
        # Check if `item` is a list (e.g. [1, 2]) or a single value (e.g. 6).
        if isinstance(item, list):
            # Why call `flatten_list(item)` again?
            # Because `item` itself might have MORE lists inside it (like [3, [4, 5]]).
            # A simple loop only opens 1 layer, so calling `flatten_list(item)` (recursion)
            # keeps opening inner lists until only single numbers are left, then `extend` adds them to `flat`.
            flat.extend(flatten_list(item))
        else:
            # If `item` is just a normal number/value, add it directly to `flat`.
            flat.append(item)

    return flat
    # Time Complexity: O(n) -> Every individual non-list element (total n items) is visited once.
    # Space Complexity: O(n + d) -> Output list holds n items; recursion stack uses O(d) where d is max nesting depth.


print(flatten_list([[1, 2], [3, [4, 5]], 6]))  # [1, 2, 3, 4, 5, 6]