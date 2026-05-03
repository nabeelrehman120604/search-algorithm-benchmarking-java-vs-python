import matplotlib.pyplot as plt

nodes = [10000, 20000, 40000, 60000, 80000, 100000, 200000, 500000]
java_times = [5.217, 8.818, 14.203, 26.559, 32.636, 46.969, 76.682, 224.460]
python_times = [3.671, 13.396, 43.467, 80.617, 114.399, 141.803, 321.228, 969.520]

plt.plot(nodes, java_times, marker='o', label='Java')
plt.plot(nodes, python_times, marker='s', label='Python', color='red')
plt.title('Comparison of Java and Python in Breadth First Search')
plt.xlabel('Number of Nodes')
plt.ylabel('Execution Time (ms)')
plt.xlim(left=0)
plt.ylim(bottom=0)
plt.legend()
plt.show()
