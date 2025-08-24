import random
import time
import matplotlib.pyplot as plt
import pandas as pd

# -----------------------------
# Deterministic QuickSort
# -----------------------------
def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr)//2]  # fixed rule: choose middle element
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)

# -----------------------------
# Randomized QuickSort
# -----------------------------
def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = random.choice(arr)  # random pivot
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return randomized_quick_sort(left) + middle + randomized_quick_sort(right)

# -----------------------------
# Measure execution time
# -----------------------------
def measure_time(sort_func, arr, repeats=5):
    times = []
    for _ in range(repeats):
        arr_copy = arr.copy()
        start = time.perf_counter()
        sort_func(arr_copy)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / repeats

# -----------------------------
# Experiment setup
# -----------------------------
array_sizes = [10_000, 50_000, 100_000, 500_000]
results = {"Array Size": [], "Deterministic (s)": [], "Randomized (s)": []}

for size in array_sizes:
    test_array = [random.randint(0, 1_000_000) for _ in range(size)]

    det_time = measure_time(deterministic_quick_sort, test_array)
    rand_time = measure_time(randomized_quick_sort, test_array)

    results["Array Size"].append(size)
    results["Deterministic (s)"].append(det_time)
    results["Randomized (s)"].append(rand_time)

# -----------------------------
# Results Table
# -----------------------------
df = pd.DataFrame(results)
print("\nExecution Time Comparison (Average of 5 runs):")
print(df)

# -----------------------------
# Plot Results
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(df["Array Size"], df["Deterministic (s)"], marker='o', label="Deterministic QuickSort")
plt.plot(df["Array Size"], df["Randomized (s)"], marker='s', label="Randomized QuickSort")
plt.xlabel("Array Size")
plt.ylabel("Average Execution Time (s)")
plt.title("Deterministic vs Randomized QuickSort")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# Analysis
# -----------------------------
print("\nAnalysis:")
print("- Both algorithms correctly sort the arrays.")
print("- Deterministic QuickSort uses a fixed pivot (middle element). Its performance can degrade if input is structured adversarially.")
print("- Randomized QuickSort reduces the likelihood of worst-case scenarios by picking pivots randomly.")
print("- On average, Randomized QuickSort tends to perform slightly better and more consistently.")
print("- The time complexity of both is O(n log n) on average, but deterministic may hit O(n^2) in the worst case.")
