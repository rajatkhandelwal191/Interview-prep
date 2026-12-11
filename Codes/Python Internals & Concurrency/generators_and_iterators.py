# Generators (`yield`): Produce items ONE AT A TIME lazily instead of loading
# everything into a list in RAM. Ideal for huge files or streaming data.

def read_large_lines(lines: list[str]):
    # Simulates reading a 10GB log file line-by-line without loading it all into memory.
    for line in lines:
        if "ERROR" in line:
            yield line.strip()  # Pauses here and returns one matching line at a time


sample_logs = [
    "INFO: Server started",
    "ERROR: Database timeout",
    "INFO: Health check OK",
    "ERROR: Out of memory",
]

# Using the generator: memory stays O(1) regardless of file size!
for error_line in read_large_lines(sample_logs):
    print("Found:", error_line)

# Time Complexity: O(n) -> Visits each line once.
# Space Complexity: O(1) -> Only 1 line is in memory at any moment (vs O(n) for a list).
