def count_vowels_and_consonants(s: str) -> tuple[int, int]:
    # Use a set for O(1) vowel lookup
    vowels = {"a", "e", "i", "o", "u"}
    v_count = 0
    c_count = 0

    for char in s.lower():
        # Filter strictly for alphabetic characters; ignores spaces, digits, and punctuation
        if char.isalpha():
            if char in vowels:
                v_count += 1
            else:
                c_count += 1

    return v_count, c_count
    # Time Complexity: O(n) -> Iterates once through every character in the string of length n.
    # Space Complexity: O(1) -> Vowel set has fixed size (5) and counters use constant memory.


print(count_vowels_and_consonants("Hello 123 World!"))  # (3, 7)