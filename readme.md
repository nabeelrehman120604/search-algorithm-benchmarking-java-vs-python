# 🔍 Performance Measurement of Popular Search Algorithms (Java & Python)

## 📌 Abstract

This project presents a comprehensive experimental analysis of widely used search algorithms implemented in **Python** and **Java**, with a focus on **performance benchmarking across varying dataset sizes**. The study evaluates algorithm efficiency in practical scenarios rather than relying solely on theoretical time complexity.

The work has been developed as a **research-oriented project** and successfully **published**, contributing to the understanding of algorithm behavior across programming languages.

---

## 👨‍💻 Contributors

* **Khaja Nabeel ur Rehman**
  *Focused on Python implementation, benchmarking, and data analysis*

* **Redha Zidan**
  *Focused on Java implementation and performance evaluation*

---

## 🎯 Objectives

The primary goals of this project are:

* To **measure and compare execution time** of different search algorithms
* To analyze how algorithms behave with **increasing dataset sizes**
* To study the **impact of programming language (Python vs Java)** on performance
* To validate theoretical time complexities with **practical results**
* To generate **visual insights using plotted data**

---

## 🚀 Algorithms Covered

The project includes the following algorithms:

* **Linear Search**
  Sequential search algorithm with O(n) time complexity

* **Binary Search**
  Efficient divide-and-conquer algorithm with O(log n), requires sorted data

* **Breadth First Search (BFS)**
  Graph traversal technique using queue, guarantees shortest path

* **Depth First Search (DFS)**
  Graph traversal using recursion/stack, explores deeply

* **A* Search Algorithm**
  Heuristic-based informed search used for optimal pathfinding

---

## 📊 Dataset Description

The benchmarking process is based on **integer datasets** designed to simulate different real-world conditions:

* Datasets of **varying sizes** (small to large scale)
* Both **sorted and unsorted data** used where applicable
* Uniform data generation to ensure **fair comparison across algorithms and languages**
* Controlled input to maintain **experimental consistency**

These datasets allow evaluation of:

* Scalability
* Execution time growth
* Algorithm efficiency under load

---

## 🧪 Methodology

The project follows a structured experimental approach:

1. **Implementation Phase**

   * Each algorithm implemented in both Python and Java
   * Consistent logic maintained across languages

2. **Benchmarking Phase**

   * Execution time recorded for each dataset
   * Multiple runs performed to ensure reliability

3. **Data Collection**

   * Results stored and organized systematically
   * Separate tracking for Python and Java outputs

4. **Visualization**

   * Graphs plotted to compare performance trends
   * Execution time vs dataset size analyzed

5. **Analysis**

   * Comparison between theoretical vs practical performance
   * Language-level efficiency differences studied

---

## 🗂️ Project Structure

```
A_star/                → A* algorithm implementation and results  
BFS/                   → Breadth First Search implementation  
DFS/                   → Depth First Search implementation  
BinarySearch/          → Binary Search implementation  
LinearSearch/          → Linear Search implementation  
Plots/                 → Graphs and visualization outputs  
Research Paper Docs/   → Published research paper and documentation  
```

Each directory contains:

* Source code (Python / Java)
* Benchmarking scripts
* Output data (where applicable)

---

## 🛠️ Technologies & Tools Used

### Programming Languages

* Python
* Java

### Python Libraries

* os
* time
* NumPy
* Matplotlib

### Concepts & Techniques

* Data Structures & Algorithms
* Algorithm Analysis
* Benchmarking Techniques
* Performance Evaluation

---

## 📈 Key Findings

Some important observations from this study:

* **Binary Search** significantly outperforms Linear Search on large datasets due to logarithmic complexity
* **Linear Search** becomes inefficient as input size increases
* **BFS** guarantees shortest path but consumes more memory
* **DFS** is memory efficient but may not produce optimal results
* **AStar*** performs best in pathfinding when a good heuristic is used
* **Java generally performs faster** in execution time compared to Python in most cases

---

## ▶️ How to Use

1. Clone the repository:

   ```bash
   git clone https://github.com/nabeelrehman120604/search-algorithm-benchmarking-java-vs-python
   ```

2. Navigate to any algorithm directory

3. Run:

   * Python files using:

     ```bash
     python filename.py
     ```
   * Java files using:

     ```bash
     javac filename.java
     java filename
     ```

4. Check output and compare results

---

## 📄 Research Contribution

This project has been **formally published as a research work**, demonstrating:

* Practical benchmarking of algorithms
* Comparative study across programming languages
* Real-world validation of theoretical concepts

---

## 📌 Future Improvements

* Include larger and real-world datasets
* Add more algorithms (e.g., Jump Search, Dijkstra)
* Automate benchmarking pipeline
* Extend analysis using statistical methods

---

## 📜 License

This project is intended for **academic, research, and educational purposes only**.
