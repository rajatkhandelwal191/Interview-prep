from typing import Generator


def fibonacci_iterative(n: int) -> list[int]:
    # Build sequence iteratively using two sliding variables
    if n <= 0:
        return []
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result
    # Time Complexity: O(n) -> Computes each of the n terms in constant time.
    # Space Complexity: O(n) -> Stores n numbers in the returned list (O(1) auxiliary state variables).


def fibonacci_generator(n: int) -> Generator[int, None, None]:
    # Lazy generator yields one Fibonacci number at a time without storing the whole sequence
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
    # Time Complexity: O(n) -> Yields n values in O(1) time per step.
    # Space Complexity: O(1) -> Maintains only two integers in memory regardless of n.


print(fibonacci_iterative(7))  # [0, 1, 1, 2, 3, 5, 8]
print(list(fibonacci_generator(7)))  # [0, 1, 1, 2, 3, 5, 8]