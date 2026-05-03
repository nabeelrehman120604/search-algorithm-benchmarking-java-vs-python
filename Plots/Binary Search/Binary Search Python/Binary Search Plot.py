import matplotlib.pyplot as plt

sample_size = [5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000]
java_time = [0.009004, 0.007440, 0.005769, 0.004233, 0.004096, 0.004058, 0.007083, 0.005517]
python_time = [0.001452, 0.001535, 0.001612, 0.001655, 0.001684, 0.001693, 0.001815, 0.001875]

# --- Plot ---
plt.figure(figsize=(8, 5))
plt.plot(sample_size, java_time, color='navy', linewidth=2.8, marker='o', markersize=6, label='Java')
plt.plot(sample_size, python_time, color='red', linewidth=2.8, marker='s', markersize=6, label='Python')

# Labels & Title
plt.title("Comparison of Java and Python in Binary Search", fontsize=13, fontweight='bold')
plt.xlabel("Sample Size", fontsize=11)
plt.ylabel("Execution Time (ms)", fontsize=11)

plt.ylim(0, 0.010)

# Legend
plt.legend(fontsize=10, loc='upper right')

plt.grid(False)

plt.tight_layout()
plt.show()
