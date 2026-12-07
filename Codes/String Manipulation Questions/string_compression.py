def compress_string(s: str) -> str:
    if not s:
        return ""

    # Track consecutive runs of identical characters using a list buffer
    compressed = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            # Append previous character and its run count when character changes
            compressed.append(f"{s[i - 1]}{count}")
            count = 1

    # Append the final character run after loop finishes
    compressed.append(f"{s[-1]}{count}")
    return "".join(compressed)
    # Time Complexity: O(n) -> Single pass through the string of length n; list append and final join are O(n).
    # Space Complexity: O(n) -> Output list stores at most 2n characters in the worst case (all unique chars).


print(compress_string("aaabbc"))  # "a3b2c1"