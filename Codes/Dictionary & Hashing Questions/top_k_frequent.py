def top_k_frequent(items: list, k: int) -> list:
    # Step 1: Count frequency of every item using a hash map
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    # Step 2: Bucket sort by frequency (index = frequency, value = list of items with that frequency)
    buckets = [[] for _ in range(len(items) + 1)]
    for item, freq in counts.items():
        buckets[freq].append(item)

    # Step 3: Collect top k items from highest frequency bucket downward
    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for item in buckets[freq]:
            result.append(item)
            if len(result) == k:
                return result
    return result
    # Time Complexity: O(n) -> Counting, bucketing, and collecting each take linear time (avoids O(n log n) sort).
    # Space Complexity: O(n) -> Frequency map and buckets list store at most n elements.


print(top_k_frequent(["ai", "ml", "ai", "rag", "ml", "ai"], 2))  # ['ai', 'ml']