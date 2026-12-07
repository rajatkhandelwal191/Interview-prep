def reverse_words_in_place(s: str) -> str:
    # Split sentence into individual words, reverse each word via slicing [::-1], and rejoin with spaces
    words = s.split(" ")
    reversed_words = [word[::-1] for word in words]
    return " ".join(reversed_words)
    # Time Complexity: O(n) -> Splitting, reversing each slice, and joining each process n total characters once.
    # Space Complexity: O(n) -> Stores the list of split words and reversed substrings proportional to input length n.


print(reverse_words_in_place("Hello World"))  # "olleH dlroW"