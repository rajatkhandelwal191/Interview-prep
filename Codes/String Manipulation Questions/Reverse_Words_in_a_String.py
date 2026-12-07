# Approach: Split the string into a list of words, reverse the list, and join them back together with spaces. (Note: In your example, "The" became "the", so .lower() is included).

s = "The language of order"

# Split by whitespace -> reverse list -> join with space -> lowercase
words = s.split()
reversed_s = " ".join(words[::-1]).lower()

print(reversed_s)  # Output: "order of language the"

# Time Complexity: $O(n)$Why:s.split() scans every character in the string of length $n$ once to separate words ($O(n)$).words[::-1] reverses the list of $w$ words ($O(w)$, where $w \le n$)." ".join(...) and .lower() each traverse all $n$ characters once to construct the new string ($O(n)$).Since Python strings are immutable, every string transformation creates a new string in linear time, making the overall complexity $O(n)$.

# Space Complexity: $O(n) $Why: s.split() creates a list holding all words from the original string, requiring memory proportional to the input length $n$