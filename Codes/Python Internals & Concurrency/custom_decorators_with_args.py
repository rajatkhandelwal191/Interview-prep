import time
from functools import wraps


# 1. Simple Decorator (no arguments): Measures execution time of any function.
def timer(func):
    @wraps(func)  # Preserves `func.__name__` and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f}s")
        return result
    return wrapper


# 2. Decorator WITH Arguments: Needs 3 nested functions!
#    Outer (`retry`) takes decorator args -> Middle (`decorator`) takes `func` -> Inner (`wrapper`) runs `func`.
def retry(max_attempts: int = 3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt == max_attempts:
                        raise
        return wrapper
    return decorator


@timer
@retry(max_attempts=3)
def unstable_api_call():
    print("Calling API...")
    return "Success!"


print(unstable_api_call())
