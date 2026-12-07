from collections import defaultdict


def invert_dict(d: dict) -> dict:
    # Group original keys into a list under their shared value to prevent overwriting collisions
    inverted = defaultdict(list)

    for key, value in d.items():
        inverted[value].append(key)

    return dict(inverted)
    # Time Complexity: O(n) -> Iterates once through all n key-value pairs in the dictionary.
    # Space Complexity: O(n) -> New dictionary stores all n keys grouped under their corresponding values.


print(invert_dict({"a": 1, "b": 2, "c": 1}))  # {1: ['a', 'c'], 2: ['b']}