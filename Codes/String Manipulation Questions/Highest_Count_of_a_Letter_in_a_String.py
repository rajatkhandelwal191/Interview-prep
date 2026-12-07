# Approach: Use a hash map (Python dictionary or collections.Counter) to count the frequency of each character in a single pass, then find the maximum count.

from collections import Counter

s = "aabbbcccdddcea"

# Option A: Manual dictionary (often preferred in interviews to show logic)
counts = {}
for char in s:
    counts[char] = counts.get(char, 0) + 1

max_count = max(counts.values())
# If you also want which letter(s) have that count:
# max_chars = [k for k, v in counts.items() if v == max_count]

print(max_count)  # Output: 3 (both 'b' and 'c' appear 3 times)

# Option B: Pythonic shortcut using Counter
# max_count = max(Counter(s).values())

# Time Complexity: $O(n)$Why: We iterate through the string of length $n$ once to build the frequency dictionary ($O(n)$). Then max(counts.values()) scans the unique keys (at most 26 lowercase letters, which is $O(1)$ or at most $O(n)$). Total time is $O(n) + O(n) = O(n)$

# Space Complexity: $O(k)$ (or $O(1)$ for fixed alphabet)Why: The dictionary stores at most $k$ unique characters. For standard English letters, $k \le 26$ (constant space).