def compress_string(s: str) -> str:
    # String Compression: Replace consecutive repeating characters with <char><count>
    # Example: "aaabbc" -> "a3b2c1"
    if not s:
        return ""

    compressed = []  # Use a list instead of `+=` string concatenation (which is O(n^2))
    count = 1        # `s[0]` is already seen once, so start count at 1

    # Start from index 1 so we can compare each character `s[i]` with the previous one `s[i - 1]`
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1  # Same character continues -> increment run count
        else:
            # Character changed -> save the previous character and its count, then reset count
            compressed.append(f"{s[i - 1]}{count}")
            count = 1

    # The loop only appends when a character *changes*, so the very last run (e.g., 'c1')
    # hasn't been appended yet. Append `s[-1]` and its `count` after the loop ends.
    compressed.append(f"{s[-1]}{count}")
    return "".join(compressed)
    # Time Complexity: O(n) -> Single pass through the string of length n; list append and final join are O(n).
    # Space Complexity: O(n) -> Output list stores at most 2n characters in the worst case (all unique chars).


print(compress_string("aaabbc"))  # "a3b2c1"