def fizzbuzz(n: int = 100) -> None:
    # Check divisibility by 15 (both 3 and 5) first so it isn't shadowed by 3 or 5 alone
    for i in range(1, n + 1):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
    # Time Complexity: O(n) -> Iterates from 1 to n performing O(1) modulo checks each step.
    # Space Complexity: O(1) -> Prints directly without storing a list in memory.


fizzbuzz(15)