def find_duplicates(arr: list[int]) -> list[int]:
    # `seen` stores every unique number we've encountered so far (O(1) lookup).
    seen = set()
    # `added` stores numbers we've already put into `duplicates`.
    # Without `added`, a number appearing 3+ times (e.g. [2, 2, 2]) would be appended multiple times.
    added = set()
    duplicates = []

    for num in arr:
        # If `num` is already in `seen`, this is at least the second time we've seen it (it's a duplicate).
        if num in seen:
            # Only append it to `duplicates` if we haven't recorded it yet.
            if num not in added:
                duplicates.append(num)
                added.add(num)  # Mark as recorded so future occurrences are ignored.
        else:
            # First time seeing `num`: record it in `seen` for future checks.
            seen.add(num)

    return duplicates
    # Time Complexity: O(n) -> Single linear pass; set lookups and insertions are O(1) average.
    # Space Complexity: O(n) -> Sets and output list store up to n elements in the worst case.


print(find_duplicates([1, 2, 3, 2, 4, 1]))  # [2, 1] (or [1, 2] if sorted)