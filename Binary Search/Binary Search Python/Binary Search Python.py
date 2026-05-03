import time

# List of dataset file paths (cleaned)
file_paths = [
    "level_1_5000_sorted_ints.txt",
    "level_2_10000_sorted_ints.txt",
    "level_3_15000_sorted_ints.txt",
    "level_4_20000_sorted_ints.txt",
    "level_5_25000_sorted_ints.txt",
    "level_6_30000_sorted_ints.txt",
    "level_7_35000_sorted_ints.txt",
    "level_8_40000_sorted_ints.txt",
]

# Binary search function
def binary_search(data, target):
    left, right = 0, len(data) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  # not found

# Function to load dataset and run benchmark
def search(file_path):
    dataset = []

    # Load dataset from file
    try:
        with open(file_path, "r") as f:
            for line in f:
                dataset.append(int(line.strip()))
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return

    # Ensure dataset has enough elements
    if len(dataset) < 4000:
        print("Dataset has fewer than 4000 elements!")
        return

    target = dataset[-1]  # search for last element

    # --- Warm up dummy searches ---
    for _ in range(1000):
        binary_search(dataset, target)

    # --- Actual timing measurement ---
    iterations = 10000
    start = time.perf_counter()
    for _ in range(iterations):
        binary_search(dataset, target)
    end = time.perf_counter()

    avg_time_ms = (end - start) * 1000 / iterations
    print(f"{file_path}: Average time per search: {avg_time_ms:.5f} ms")

# Run benchmark for all datasets
for path in file_paths:
    search(path)