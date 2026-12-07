def is_anagram(s1: str, s2: str) -> bool:
    # Early exit: strings of different lengths can never be anagrams
    if len(s1) != len(s2):
        return False

    # Count character frequencies for s1, then decrement for s2
    counts = {}
    for char in s1:
        counts[char] = counts.get(char, 0) + 1

    for char in s2:
        if char not in counts or counts[char] == 0:
            return False
        counts[char] -= 1

    return True
    # Time Complexity: O(n) -> Single pass over s1 and single pass over s2 (faster than sorting which is O(n log n)).
    # Space Complexity: O(k) -> Hash map stores up to k unique characters (O(1) for standard ASCII/English alphabet).


print(is_anagram("listen", "silent"))  # True