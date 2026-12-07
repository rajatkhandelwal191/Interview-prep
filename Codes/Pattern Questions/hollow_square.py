# Pattern for n = 5:
# * * * * *
# *       *
# *       *
# *       *
# * * * * *


def print_hollow_square(n: int) -> None:
    for row in range(n):
        # Print full stars on the first row (0) and last row (n - 1)
        if row == 0 or row == n - 1:
            print("* " * n)
        else:
            # Middle rows have a star at the start, (n - 2) double-spaces inside, and a star at the end
            inner_spaces = "  " * (n - 2)
            print(f"* {inner_spaces}*")
    # Time Complexity: O(n^2) -> Constructs and prints n rows of width ~2n characters.
    # Space Complexity: O(n) -> Temporary row string holds ~2n characters per iteration.


print_hollow_square(5)