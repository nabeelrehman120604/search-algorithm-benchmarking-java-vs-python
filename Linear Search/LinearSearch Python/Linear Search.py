import time

# List of dataset file paths
file_paths = [
    "Linear Search Dataset/level_1_5000_ints.txt",
    "Linear Search Dataset/level_2_10000_ints.txt",
    "Linear Search Dataset/level_3_15000_ints.txt",
    "Linear Search Dataset/level_4_20000_ints.txt",
    "Linear Search Dataset/level_5_25000_ints.txt",
    "Linear Search Dataset/level_6_30000_ints.txt",
    "Linear Search Dataset/level_7_35000_ints.txt",
    "Linear Search Dataset/level_8_40000_ints.txt",
]

# Linear search function
def linear_search(data, target):
    for i, value in enumerate(data):
        if value == target:
            return i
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

    if len(dataset) < 4000:
        print("Dataset has fewer than 4000 elements!")
        return

    target = dataset[-1]  # search for last element

    # --- Warm up (dummy searches) ---
    for _ in range(1000):
        linear_search(dataset, target)

    # --- Actual timing measurement ---
    iterations = 10000
    start = time.perf_counter()
    for _ in range(iterations):
        linear_search(dataset, target)
    end = time.perf_counter()

    avg_time_ms = (end - start) * 1000 / iterations
    print(f"{file_path}: Average time per search: {avg_time_ms:.8f} ms")

# Run benchmark for all datasets
for path in file_paths:
    search(path)