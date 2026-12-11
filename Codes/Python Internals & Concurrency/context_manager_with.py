import time
from contextlib import contextmanager


# Context Managers (`with ...:`): Automatically run setup before a block
# and cleanup/teardown after it—even if an error happens inside the block.

# Approach 1: Class-based (`__enter__` and `__exit__`)
class TimerContext:
    def __enter__(self):
        self.start = time.perf_counter()
        return self  # Available as `as t`

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        print(f"[Class Timer] Elapsed: {elapsed:.4f}s")
        # Returning False (or None) lets any exception propagate normally.


# Approach 2: Function-based using `@contextmanager` + `yield`
@contextmanager
def db_connection(db_name: str):
    print(f"Opening connection to {db_name}...")
    try:
        yield f"conn({db_name})"  # Code inside `with` runs here
    finally:
        print(f"Closing connection to {db_name}.")  # Always runs, even on error


with TimerContext():
    with db_connection("users_db") as conn:
        print("Running query on", conn)
