import time
from functools import wraps
from collections import Counter

# 1. Timing Decorator (wraps any function to measure how long it takes to run)
def timer_decorator(func):
    # `@wraps(func)` preserves `func`'s original name (`__name__`) and docstring on `wrapper`
    # so `func.__name__` prints "first_non_repeating" instead of "wrapper".
    @wraps(func)
    # `*args` collects any positional arguments as a tuple (e.g. ("swiss",)).
    # `**kwargs` collects any keyword arguments as a dict (e.g. {"s": "swiss"}).
    def wrapper(*args, **kwargs):
        start = time.perf_counter()           # 1. Record start time
        result = func(*args, **kwargs)        # 2. Unpack & forward args/kwargs to the original function
        end = time.perf_counter()             # 3. Record end time
        print(f"{func.__name__} ran in {end - start:.6f} seconds")
        return result                         # 4. Return the original function's result
    return wrapper

# 2. First non-repeating character in "swiss"
# `@timer_decorator` is shorthand for: first_non_repeating = timer_decorator(first_non_repeating)
@timer_decorator
def first_non_repeating(s: str):
    counts = Counter(s)  # {'s': 3, 'w': 1, 'i': 1}
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None

# How it runs when called:
# first_non_repeating("swiss") -> calls wrapper("swiss") -> runs first_non_repeating("swiss") -> prints time -> returns 'w'