import asyncio
import time


# Asyncio Concurrency: Run multiple I/O-bound tasks (like LLM/API calls) at the same time
# instead of waiting for each one to finish before starting the next.

async def call_llm(prompt_id: int, sem: asyncio.Semaphore) -> str:
    # `Semaphore(2)` limits concurrency to at most 2 calls running at once (rate limiting).
    async with sem:
        await asyncio.sleep(0.5)  # Non-blocking wait (simulates network I/O)
        return f"Response for prompt {prompt_id}"


async def main():
    sem = asyncio.Semaphore(2)  # Max 2 concurrent requests
    start = time.perf_counter()

    # `asyncio.gather` launches all 5 coroutines concurrently and waits for all results.
    tasks = [call_llm(i, sem) for i in range(1, 6)]
    results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start
    print("Results:", results)
    print(f"Total time with Semaphore(2): {elapsed:.2f}s (vs 2.50s sequential)")


asyncio.run(main())
