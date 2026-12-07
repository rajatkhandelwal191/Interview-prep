def merge_sorted_lists(l1: list[int], l2: list[int]) -> list[int]:
    # Two-pointer approach comparing the smallest unpicked element from each list
    i, j = 0, 0
    merged = []

    while i < len(l1) and j < len(l2):
        if l1[i] <= l2[j]:
            merged.append(l1[i])
            i += 1
        else:
            merged.append(l2[j])
            j += 1

    # Append any remaining elements from whichever list still has items left
    merged.extend(l1[i:])
    merged.extend(l2[j:])

    return merged
    # Time Complexity: O(n + m) -> Each element from l1 (length n) and l2 (length m) is processed once.
    # Space Complexity: O(n + m) -> Allocates a new merged list holding all n + m elements.


print(merge_sorted_lists([1, 3, 5], [2, 4, 6]))  # [1, 2, 3, 4, 5, 6]