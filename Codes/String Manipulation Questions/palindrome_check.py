def is_palindrome_strict(s: str) -> bool:
    # Two-pointer approach: compare characters from both ends moving inward
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
    # Time Complexity: O(n) -> Scans at most n/2 character pairs once.
    # Space Complexity: O(1) -> Uses only two integer pointers, no extra string copies.


def is_palindrome_alphanumeric(s: str) -> bool:
    # Two-pointer approach skipping non-alphanumeric characters and ignoring case
    left, right = 0, len(s) - 1
    while left < right:
        # Move left pointer forward until an alphanumeric character is found
        while left < right and not s[left].isalnum():
            left += 1
        # Move right pointer backward until an alphanumeric character is found
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare lowercase versions of valid characters
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
    # Time Complexity: O(n) -> Each character is visited at most once by left or right pointer.
    # Space Complexity: O(1) -> Avoids creating a new filtered string in memory.


print(is_palindrome_strict("madam"))  # True
print(is_palindrome_alphanumeric("A man, a plan, a canal: Panama"))  # True