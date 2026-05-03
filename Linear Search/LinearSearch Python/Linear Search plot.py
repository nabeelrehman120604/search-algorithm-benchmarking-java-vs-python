import matplotlib.pyplot as plt

# --- Data ---
sample_size = [5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000]
java_time = [0.007387, 0.014836, 0.022180, 0.029654, 0.039595, 0.046089, 0.054585, 0.062778]
python_time = [0.270491, 0.565209, 0.818377, 1.075892, 1.375556, 1.597479, 2.061335, 2.526917]

# --- Plot ---
plt.figure(figsize=(8, 5))
plt.plot(sample_size, java_time, color='navy', linewidth=2.5, marker='o', label='Java')
plt.plot(sample_size, python_time, color='red', linewidth=2.5, marker='s', label='Python')

# Labels & Title
plt.title("Comparison of Java and Python in Linear Search", fontsize=13, fontweight='bold')
plt.xlabel("Sample Size", fontsize=11)
plt.ylabel("Execution Time (ms)", fontsize=11)

# Use log scale to make both visible on one axis
plt.yscale('log')

# Legend
plt.legend(fontsize=10, loc='upper left')
plt.grid(False)

plt.tight_layout()
plt.show()
