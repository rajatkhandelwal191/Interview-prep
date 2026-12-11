def longest_common_prefix(strs: list[str]) -> str:
    # Longest Common Prefix: Find the longest starting substring shared by all words.
    if not strs:
        return ""

    # Start by assuming the first word is the common prefix,
    # then shrink it from the end until every other word starts with it.
    prefix = strs[0]
    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix
    # Time Complexity: O(S) where S is the sum of all characters in all strings.
    # Space Complexity: O(1) extra space (excluding the prefix slice).


print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
print(longest_common_prefix(["dog", "racecar", "car"]))     # ""
