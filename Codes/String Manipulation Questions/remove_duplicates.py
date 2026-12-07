def remove_duplicates(s: str) -> str:
    # Use a set for O(1) lookup of seen characters and a list to collect results in order
    seen = set()
    result = []

    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)

    # Join list once at the end instead of string concatenation (+=) in a loop (which is O(n^2))
    return "".join(result)
    # Time Complexity: O(n) -> Iterates through string once; set lookups/insertions are O(1) average.
    # Space Complexity: O(n) -> Stores up to n characters in the seen set and result list.


print(remove_duplicates("programming"))  # "progamin"