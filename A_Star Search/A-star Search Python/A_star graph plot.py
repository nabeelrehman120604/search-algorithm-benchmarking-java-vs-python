import matplotlib.pyplot as plt

nodes = [10000, 20000, 40000, 60000, 80000, 100000, 200000, 500000]
java_times = [4.225, 3.987, 13.028, 5.425, 2.852, 2.136, 180.055, 106.257]
python_times = [17.542, 8.987, 103.371, 41.598, 31.038, 20.197, 1252.108, 797.308]

plt.plot(nodes, java_times, marker='o', label='Java')
plt.plot(nodes, python_times, marker='s', label='Python', color='red')
plt.title('Comparison of Java and Python in A* Search')
plt.xlabel('Number of Nodes')
plt.ylabel('Execution Time (ms)')
plt.xlim(left=0)
plt.ylim(bottom=0)
plt.legend()
plt.show()
