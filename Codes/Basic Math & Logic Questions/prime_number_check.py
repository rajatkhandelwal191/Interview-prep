import math


def is_prime(n: int) -> bool:
    # Numbers less than 2 are not prime
    if n < 2:
        return False
    # Check divisibility only up to sqrt(n); factors always come in pairs around sqrt(n)
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
    # Time Complexity: O(sqrt(n)) -> Loop runs at most sqrt(n) iterations.
    # Space Complexity: O(1) -> Uses constant memory.


def primes_up_to(n: int) -> list[int]:
    # Sieve of Eratosthenes: mark multiples of each prime starting from 2
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False

    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            # Mark all multiples of i starting from i*i as non-prime
            for multiple in range(i * i, n + 1, i):
                sieve[multiple] = False

    return [num for num, prime in enumerate(sieve) if prime]
    # Time Complexity: O(n log log n) -> Classic Sieve of Eratosthenes complexity.
    # Space Complexity: O(n) -> Boolean array of size n + 1.


print(is_prime(29))  # True
print(primes_up_to(20))  # [2, 3, 5, 7, 11, 13, 17, 19]