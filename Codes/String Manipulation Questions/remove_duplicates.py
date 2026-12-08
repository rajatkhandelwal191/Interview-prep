def remove_duplicates(s: str) -> str:
    # `seen` stores characters we've already encountered (O(1) lookup).
    # We use a separate `set` because checking `char not in result` on a list would be O(n) each time.
    seen = set()
    # `result` preserves the original order of first appearances (a `set` alone doesn't guarantee order).
    result = []

    for char in s:
        # Only keep `char` if this is the first time we've seen it.
        if char not in seen:
            seen.add(char)      # Mark `char` as seen so future duplicates are skipped.
            result.append(char) # Add `char` to the output in its original order.

    # Join list once at the end instead of string concatenation (+=) in a loop (which is O(n^2))
    return "".join(result)
    # Time Complexity: O(n) -> Iterates through string once; set lookups/insertions are O(1) average.
    # Space Complexity: O(n) -> Stores up to n characters in the seen set and result list.


print(remove_duplicates("programming"))  # "progamin"