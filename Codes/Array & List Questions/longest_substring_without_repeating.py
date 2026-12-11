def length_of_longest_substring(s: str) -> int:
    # Sliding Window + Set: Find the length of the longest substring without repeating characters.
    # `left` is the start of our window, `right` moves forward one character at a time.
    seen = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        # If s[right] is already in our window, shrink the window from the left
        # until that duplicate character is removed.
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])
        max_len = max(max_len, right - left + 1)

    return max_len
    # Time Complexity: O(n) -> Each character is added and removed from `seen` at most once.
    # Space Complexity: O(min(n, k)) -> `seen` stores at most the unique characters in the window.


print(length_of_longest_substring("abcabcbb"))  # 3 ("abc")
