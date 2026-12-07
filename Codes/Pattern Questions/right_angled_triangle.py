# Pattern for n = 5:
# *
# * *
# * * *
# * * * *
# * * * * *


def print_right_triangle(n: int) -> None:
    # Outer loop controls the row number (1 to n)
    for row in range(1, n + 1):
        # Multiply "* " by row count to print exact number of stars for that row
        print("* " * row)
    # Time Complexity: O(n^2) -> Prints 1 + 2 + ... + n = n(n+1)/2 total characters.
    # Space Complexity: O(n) -> Temporary string of length up to 2n created per row.


print_right_triangle(5)