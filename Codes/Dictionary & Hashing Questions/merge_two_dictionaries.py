def merge_and_sum_dicts(d1: dict[str, int], d2: dict[str, int]) -> dict[str, int]:
    # Copy first dictionary so original input is not mutated
    merged = d1.copy()

    # Add values from second dictionary, summing if key already exists
    for key, value in d2.items():
        merged[key] = merged.get(key, 0) + value

    return merged
    # Time Complexity: O(n + m) -> Copying d1 takes O(n) and iterating d2 takes O(m).
    # Space Complexity: O(n + m) -> New dictionary holds at most n + m unique keys.


print(merge_and_sum_dicts({"a": 10, "b": 20}, {"b": 5, "c": 15}))  # {'a': 10, 'b': 25, 'c': 15}