def first_unique_char(s: str) -> str | None:
    # Step 1: Count frequency of every character using a hash map
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    # Step 2: Iterate through the original string to preserve order and find the first count == 1
    for char in s:
        if counts[char] == 1:
            return char
    return None
    # Time Complexity: O(n) -> Two separate linear passes over the string of length n (O(2n) = O(n)).
    # Space Complexity: O(k) -> Hash map stores at most k unique characters (O(1) if fixed alphabet like 26 letters).


print(first_unique_char("swiss"))  # 'w'