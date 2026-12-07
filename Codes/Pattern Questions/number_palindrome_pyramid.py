# Pattern for n = 4:
#       1
#     2 1 2
#   3 2 1 2 3
# 4 3 2 1 2 3 4


def print_number_palindrome_pyramid(n: int) -> None:
    for row in range(1, n + 1):
        # Leading spaces (2 spaces per missing number to match single-digit + space width)
        spaces = "  " * (n - row)
        # Descending part: row down to 1
        descending = [str(i) for i in range(row, 0, -1)]
        # Ascending part: 2 up to row
        ascending = [str(i) for i in range(2, row + 1)]

        print(spaces + " ".join(descending + ascending))
    # Time Complexity: O(n^2) -> Row i builds and prints 2i - 1 numbers; summed over n rows = O(n^2).
    # Space Complexity: O(n) -> Temporary lists for each row hold at most 2n - 1 strings.


print_number_palindrome_pyramid(4)