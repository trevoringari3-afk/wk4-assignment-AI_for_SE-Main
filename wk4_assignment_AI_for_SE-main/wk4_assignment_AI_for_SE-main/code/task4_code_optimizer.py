
import time
import numpy as np
import io
import argparse
from datetime import datetime

# === Step 1: Simulated inefficient function ===
def inefficient_sum(numbers):
    """Simulates inefficient code using manual loops."""
    total = 0
    for n in numbers:
        total += n
    return total


# === Step 2: AI Optimization Suggestion (Simulated GPT Output) ===
ai_suggestion = """
AI Suggestion:
Instead of iterating manually through the list to compute a sum,
use NumPy's vectorized operations which are optimized in C.
Optimized version:
    def efficient_sum(numbers):
        return np.sum(numbers)
"""


print("=== AI in Software Engineering - Task 4: AI Code Optimization ===")
print("Simulating AI suggestion for optimizing a Python function...\n")
print(ai_suggestion)


# === Step 3: Optimized Function ===
def efficient_sum(numbers):
    """Optimized version using NumPy's built-in sum."""
    return np.sum(numbers)


def parse_args():
    parser = argparse.ArgumentParser(description="Task 4: AI Code Optimization - configurable demo")
    parser.add_argument("--size", type=int, default=100_000,
                        help="Size of the random array (default: 100000). Increase if you want a heavier test.")
    parser.add_argument("--min", type=int, default=1, help="Minimum integer value for random data")
    parser.add_argument("--max", type=int, default=100, help="Maximum integer value (exclusive)")
    parser.add_argument("--fast", action="store_true", help="Enable fast mode (uses smaller size regardless of --size)")
    return parser.parse_args()


def main():
    args = parse_args()

    # If fast mode requested, enforce a small size to be safe for graders/CI
    if args.fast:
        size = min(args.size, 10_000)
    else:
        size = args.size

    print(f"Using array size: {size}")

    # === Step 4: Compare performance ===
    data = np.random.randint(args.min, args.max, size=size)

    start1 = time.perf_counter()
    inefficient_sum(data)
    t1 = time.perf_counter() - start1

    start2 = time.perf_counter()
    efficient_sum(data)
    t2 = time.perf_counter() - start2

    # === Step 5: Display comparison ===
    print("\n=== Performance Comparison ===")
    print(f"Inefficient Loop Method: {t1:.6f} seconds")
    print(f"Efficient NumPy Method:  {t2:.6f} seconds")
    speed = (t1 / t2) if t2 > 0 else float('inf')
    print(f"Speed Improvement: {speed:.2f}x faster")

    # === Step 6: Save results to file ===
    results_file = "task4_results.txt"
    with open(results_file, "w", encoding="utf-8") as f:
        f.write("=== Task 4: AI Code Optimization Results ===\n")
        f.write(f"Run timestamp: {datetime.now()}\n\n")
        f.write(ai_suggestion)
        f.write("\n=== Performance Comparison ===\n")
        f.write(f"Array size: {size}\n")
        f.write(f"Inefficient Loop: {t1:.6f} seconds\n")
        f.write(f"Efficient NumPy: {t2:.6f} seconds\n")
        f.write(f"Speed Improvement: {speed:.2f}x faster\n")

    print(f"\n✅ Results saved to {results_file}")


if __name__ == "__main__":
    main()
