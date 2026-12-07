# Pattern for n = 5:
# * * * * *
# * * * *
# * * *
# * *
# *


def print_inverted_triangle(n: int) -> None:
    # Outer loop counts backward from n down to 1
    for row in range(n, 0, -1):
        print("* " * row)
    # Time Complexity: O(n^2) -> Total characters printed across all rows is n(n+1)/2.
    # Space Complexity: O(n) -> Temporary string of length up to 2n created per row.


print_inverted_triangle(5)