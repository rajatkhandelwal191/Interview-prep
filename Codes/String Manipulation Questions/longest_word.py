def find_longest_word(s: str) -> str:
    # Split by whitespace to extract words cleanly
    words = s.split()
    if not words:
        return ""

    # Track the longest word seen so far without sorting
    longest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word

    return longest
    # Time Complexity: O(n) -> s.split() scans n characters once; loop compares word lengths in O(w) where w <= n.
    # Space Complexity: O(n) -> s.split() creates a list of words occupying memory proportional to input length n.


print(find_longest_word("I love building AI agents"))  # "building"