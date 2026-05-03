import time
import os
from collections import deque

class Graph:
    def __init__(self, n): 
        self.nodes = n
        self.adj = [[] for _ in range(n + 1)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)  # undirected

    def bfs(self, start, visited):
        queue = deque([start])
        visited[start] = True

        while queue:
            node = queue.popleft()
            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)


def run_bfs(filename, level):
    with open(filename, "r") as f:
        n, m = map(int, f.readline().split())
        graph = Graph(n)
        for _ in range(m):
            u, v = map(int, f.readline().split())
            graph.add_edge(u, v)

    # warm-up run to fill caches
    graph.bfs(1, [False] * (n + 1))

    visited = [False] * (n + 1)
    start_time = time.perf_counter_ns()
    graph.bfs(1, visited)
    end_time = time.perf_counter_ns()

    elapsed_ms = (end_time - start_time) / 1_000_000.0
    print(f"Level {level} -> Nodes: {n}, Edges: {m}, BFS Time: {elapsed_ms:.3f} ms")


def main():
    base_path = "bfs_dataset/"  # same dataset path

    # Dummy warm-up using Level-1 only once
    run_bfs(os.path.join(base_path, "bfs_level_1.txt"), level=1)

    # Actual timed runs for all 8 levels
    for level in range(1, 9):
        filename = os.path.join(base_path, f"bfs_level_{level}.txt")
        run_bfs(filename, level)


if __name__ == "__main__":
    main()