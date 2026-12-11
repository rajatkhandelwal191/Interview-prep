import time
from collections import OrderedDict
from functools import lru_cache


# 1. Built-in LRU Cache: Caches function results by arguments (evicts least recently used).
@lru_cache(maxsize=128)
def expensive_computation(n: int) -> int:
    print(f"Computing for {n}...")
    return n * n


# 2. Simple In-Memory TTL (Time-To-Live) Cache using OrderedDict
# Why? `lru_cache` never expires old entries; a TTL cache expires entries after `ttl_seconds`.
class TTLCache:
    def __init__(self, max_size: int = 100, ttl_seconds: float = 60.0):
        self.cache: OrderedDict[str, tuple[object, float]] = OrderedDict()
        self.max_size = max_size
        self.ttl = ttl_seconds

    def get(self, key: str):
        if key not in self.cache:
            return None
        value, timestamp = self.cache[key]
        if time.time() - timestamp > self.ttl:
            del self.cache[key]  # Expired -> remove it
            return None
        self.cache.move_to_end(key)  # Mark as recently used
        return value

    def set(self, key: str, value: object):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = (value, time.time())
        if len(self.cache) > self.max_size:
            self.cache.popitem(last=False)  # Evict oldest item


print(expensive_computation(5))  # Computes
print(expensive_computation(5))  # Instant cache hit!

ttl = TTLCache(max_size=2, ttl_seconds=5.0)
ttl.set("user:1", {"name": "Rajat"})
print("TTL hit:", ttl.get("user:1"))
