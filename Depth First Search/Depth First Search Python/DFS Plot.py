import matplotlib.pyplot as plt

nodes = [10000, 20000, 40000, 60000, 80000, 100000, 200000, 500000]
java_times = [7.552, 7.421, 13.067, 26.438, 27.037, 38.354, 63.495, 193.537]
python_times = [3.751, 13.713, 48.637, 78.174, 106.080, 138.614, 307.667, 920.437]

plt.plot(nodes, java_times, marker='o', label='Java')
plt.plot(nodes, python_times, marker='s', label='Python', color='red')
plt.title('Comparison of Java and Python in Depth First Search')
plt.xlabel('Nodes')
plt.ylabel('Execution Time (ms)')
plt.xlim(left=0)
plt.ylim(bottom=0)
plt.legend()
plt.show()
