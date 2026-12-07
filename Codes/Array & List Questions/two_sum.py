def two_sum(arr: list[int], target: int) -> list[int]:
    # Hash map storing {number: index} for fast O(1) complement lookup
    seen = {}

    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
    # Time Complexity: O(n) -> Single pass over the list; dictionary lookups are O(1) average.
    # Space Complexity: O(n) -> Stores up to n elements in the hash map in the worst case.


print(two_sum([2, 7, 11, 15], 9))  # [0, 1]