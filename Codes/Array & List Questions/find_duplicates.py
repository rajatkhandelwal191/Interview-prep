def find_duplicates(arr: list[int]) -> list[int]:
    # Track seen items and already-recorded duplicates to avoid duplicate entries in output
    seen = set()
    added = set()
    duplicates = []

    for num in arr:
        if num in seen:
            if num not in added:
                duplicates.append(num)
                added.add(num)
        else:
            seen.add(num)

    return duplicates
    # Time Complexity: O(n) -> Single linear pass; set lookups and insertions are O(1) average.
    # Space Complexity: O(n) -> Sets and output list store up to n elements in the worst case.


print(find_duplicates([1, 2, 3, 2, 4, 1]))  # [2, 1] (or [1, 2] if sorted)