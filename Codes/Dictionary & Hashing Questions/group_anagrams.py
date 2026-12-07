from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    # Map each word's sorted character tuple (canonical key) to its list of anagrams
    anagram_map = defaultdict(list)

    for word in words:
        # Sorting characters ensures all anagrams produce the exact same tuple key
        key = tuple(sorted(word))
        anagram_map[key].append(word)

    return list(anagram_map.values())
    # Time Complexity: O(n * k log k) -> n words, each of max length k sorted in O(k log k).
    # Space Complexity: O(n * k) -> Hash map stores all n strings of average length k.


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
# [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]