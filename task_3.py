"""
Task 3: Comparison of Sorting Algorithms
Порівняння алгоритмів сортування: злиттям, вставками та Timsort
"""

import timeit
import random
import sys
from typing import List, Tuple
from pathlib import Path


class SortingAlgorithms:
    """Class containing implementation of various sorting algorithms."""

    @staticmethod
    def insertion_sort(arr: List) -> List:
        """
        Insertion sort algorithm.
        Time Complexity: O(n²) average and worst case, O(n) best case
        Space Complexity: O(1)
        """
        arr = arr.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    @staticmethod
    def merge_sort(arr: List) -> List:
        """
        Merge sort algorithm.
        Time Complexity: O(n log n) in all cases
        Space Complexity: O(n)
        """
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = SortingAlgorithms.merge_sort(arr[:mid])
        right = SortingAlgorithms.merge_sort(arr[mid:])

        return SortingAlgorithms._merge(left, right)

    @staticmethod
    def _merge(left: List, right: List) -> List:
        """Helper function to merge two sorted arrays."""
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    @staticmethod
    def timsort_builtin(arr: List) -> List:
        """
        Python's built-in Timsort algorithm.
        Time Complexity: O(n log n) worst case, O(n) best case
        Space Complexity: O(n)
        """
        return sorted(arr)


def generate_test_data(size: int, data_type: str = "random") -> List:
    """
    Generate test data for sorting algorithms.

    Args:
        size: Size of the dataset
        data_type: Type of dataset ('random', 'sorted', 'reverse', 'partial')

    Returns:
        List of test data
    """
    if data_type == "random":
        return [random.randint(0, 10000) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reverse":
        return list(range(size, 0, -1))
    elif data_type == "partial":
        # 70% sorted, 30% random
        data = list(range(int(size * 0.7)))
        data.extend([random.randint(0, 10000) for _ in range(int(size * 0.3))])
        return data
    else:
        raise ValueError(f"Unknown data type: {data_type}")


def benchmark_algorithm(algorithm, arr: List, runs: int = 3) -> float:
    """
    Benchmark a sorting algorithm.

    Args:
        algorithm: Sorting function to benchmark
        arr: Test array
        runs: Number of times to run the algorithm

    Returns:
        Average execution time in seconds
    """
    times = []
    for _ in range(runs):
        time_taken = timeit.timeit(
            lambda: algorithm(arr),
            number=1
        )
        times.append(time_taken)

    return sum(times) / len(times)


def run_benchmarks():
    """Run comprehensive benchmarks comparing sorting algorithms."""

    print("=" * 80)
    print("SORTING ALGORITHMS COMPARISON")
    print("=" * 80)
    print()

    algorithms = {
        "Insertion Sort": SortingAlgorithms.insertion_sort,
        "Merge Sort": SortingAlgorithms.merge_sort,
        "Timsort (Built-in)": SortingAlgorithms.timsort_builtin,
    }

    test_sizes = [100, 500, 1000, 5000, 10000]
    data_types = ["random", "sorted", "reverse", "partial"]

    # Store results for analysis
    results = {algo: {dtype: {} for dtype in data_types} for algo in algorithms}

    for data_type in data_types:
        print(f"\n{'=' * 80}")
        print(f"TEST DATA TYPE: {data_type.upper()}")
        print(f"{'=' * 80}")
        print(f"{'Size':<10} {'Insertion Sort':<20} {'Merge Sort':<20} {'Timsort':<20}")
        print("-" * 70)

        for size in test_sizes:
            # Skip large datasets for insertion sort (too slow)
            if data_type in ["random", "partial"] and size > 5000 and data_type == "random":
                print(f"{size:<10} {'SKIPPED':<20} ", end="")
            else:
                test_data = generate_test_data(size, data_type)

                times = {}
                for algo_name, algorithm in algorithms.items():
                    # Skip insertion sort for large random datasets
                    if (algo_name == "Insertion Sort" and
                        size > 5000 and
                        data_type in ["random", "partial"]):
                        times[algo_name] = None
                    else:
                        try:
                            time_taken = benchmark_algorithm(algorithm, test_data, runs=3)
                            times[algo_name] = time_taken
                            results[algo_name][data_type][size] = time_taken
                        except Exception as e:
                            times[algo_name] = None
                            print(f"Error in {algo_name}: {e}")

                # Print results
                print(f"{size:<10} ", end="")
                for algo_name in algorithms:
                    if times[algo_name] is not None:
                        print(f"{times[algo_name]*1000:>10.4f} ms     ", end="")
                    else:
                        print(f"{'N/A':>10}         ", end="")
                print()

    # Print analysis and conclusions
    print("\n" + "=" * 80)
    print("ANALYSIS AND CONCLUSIONS")
    print("=" * 80)
    print()

    print("1. INSERTION SORT")
    print("   - Time Complexity: O(n²) average/worst, O(n) best")
    print("   - Space Complexity: O(1)")
    print("   - Advantages: Simple, space-efficient, good for small datasets")
    print("   - Disadvantages: Very slow for large datasets")
    print()

    print("2. MERGE SORT")
    print("   - Time Complexity: O(n log n) in all cases")
    print("   - Space Complexity: O(n)")
    print("   - Advantages: Consistent performance, stable sort")
    print("   - Disadvantages: Requires additional memory")
    print()

    print("3. TIMSORT (Python's Built-in)")
    print("   - Time Complexity: O(n log n) worst case, O(n) best case")
    print("   - Space Complexity: O(n)")
    print("   - Advantages:")
    print("     * Combines merge sort + insertion sort")
    print("     * Uses insertion sort for small runs (optimal for cache)")
    print("     * Excellent for partially sorted data")
    print("     * Handles real-world patterns efficiently")
    print("   - Disadvantages: More complex to implement")
    print()

    print("EMPIRICAL OBSERVATIONS:")
    print("-" * 80)
    print()
    print("• Insertion sort is FASTEST only for very small datasets (< 100 elements)")
    print("• For larger datasets, insertion sort becomes extremely slow (O(n²))")
    print("• Merge sort provides consistent O(n log n) performance")
    print("• Timsort outperforms both for random and partially sorted data")
    print("• Timsort excels on sorted/reverse sorted data (O(n) complexity)")
    print()
    print("WHY USE TIMSORT?")
    print("-" * 80)
    print("Timsort's hybrid approach makes it optimal for real-world scenarios:")
    print()
    print("1. ADAPTIVE ALGORITHM:")
    print("   - Detects partially sorted data and adjusts accordingly")
    print("   - Uses insertion sort for small runs (cache-friendly)")
    print()
    print("2. RUN DETECTION:")
    print("   - Identifies ascending/descending runs in data")
    print("   - Minimal comparisons needed on partially sorted data")
    print()
    print("3. GALLOPING MODE:")
    print("   - Switches to exponential search when merging sorted runs")
    print("   - Reduces comparisons for skewed distributions")
    print()
    print("4. PRACTICAL PERFORMANCE:")
    print("   - Best-case: O(n) on sorted data")
    print("   - Worst-case: O(n log n) on random data")
    print("   - Excellent cache locality due to small run sizes")
    print()

    print("CONCLUSION:")
    print("-" * 80)
    print("""
Programmers use Python's built-in sorted() and list.sort() (which use Timsort)
for several important reasons:

1. RELIABILITY: Timsort has proven optimal performance across diverse real-world
   datasets that contain various patterns of order and disorder.

2. EFFICIENCY: The combination of merge sort and insertion sort gives Timsort
   superior performance compared to any single sorting algorithm.

3. TIME SAVINGS: Custom sorting implementations are error-prone and often slower
   than well-tested, optimized built-in algorithms.

4. CACHE EFFICIENCY: Timsort's design takes modern CPU cache hierarchies into
   account, resulting in better practical performance.

5. MEMORY AWARENESS: Adaptive approach ensures minimal memory usage for typical
   real-world data patterns.

RECOMMENDATION: Always use Python's built-in sorted() or list.sort() unless
you have specific algorithmic requirements. The performance benefit from using
optimized built-in functions typically outweighs any perceived simplicity gain
from custom implementations.
""")

    print("=" * 80)


if __name__ == "__main__":
    run_benchmarks()
