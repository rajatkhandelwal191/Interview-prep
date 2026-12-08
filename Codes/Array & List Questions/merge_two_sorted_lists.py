def merge_sorted_lists(l1: list[int], l2: list[int]) -> list[int]:
    # Merge Two Sorted Lists: Combine two already-sorted lists into one sorted list
    # without re-sorting from scratch.
    #
    # `i` tracks our current position in `l1`, and `j` tracks our current position in `l2`.
    i, j = 0, 0
    merged = []

    # While both lists still have unpicked elements, compare their current smallest items.
    while i < len(l1) and j < len(l2):
        if l1[i] <= l2[j]:
            merged.append(l1[i])  # `l1[i]` is smaller (or equal), so take it and advance `i`.
            i += 1
        else:
            merged.append(l2[j])  # `l2[j]` is smaller, so take it and advance `j`.
            j += 1

    # Once one list is exhausted, all remaining items in the other list are already sorted
    # and larger than everything in `merged`, so append them directly.
    merged.extend(l1[i:])
    merged.extend(l2[j:])

    return merged
    # Time Complexity: O(n + m) -> Each element from l1 (length n) and l2 (length m) is processed once.
    # Space Complexity: O(n + m) -> Allocates a new merged list holding all n + m elements.


print(merge_sorted_lists([1, 3, 5], [2, 4, 6]))  # [1, 2, 3, 4, 5, 6]