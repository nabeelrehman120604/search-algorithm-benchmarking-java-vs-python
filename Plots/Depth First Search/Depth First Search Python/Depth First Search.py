import time
import os

class Graph:
    def __init__(self, n):  
        self.nodes = n
        self.adj = [[] for _ in range(n + 1)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)  # undirected

    def dfs(self, start, visited):
        stack = [start]
        visited[start] = True
        while stack:
            node = stack.pop()
            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)


def run_dfs(filename, level):
    with open(filename, "r") as f:
        n, m = map(int, f.readline().split())
        graph = Graph(n)
        for _ in range(m):
            u, v = map(int, f.readline().split())
            graph.add_edge(u, v)

    # warm-up run to fill caches
    graph.dfs(1, [False] * (n + 1))

    visited = [False] * (n + 1)
    start_time = time.perf_counter_ns()
    graph.dfs(1, visited)
    end_time = time.perf_counter_ns()

    elapsed_ms = (end_time - start_time) / 1_000_000.0
    print(f"Level {level} -> Nodes: {n}, Edges: {m}, DFS Time: {elapsed_ms:.3f} ms")


def main():
    base_path = "dfs_datasets/"

    #Dummy warm-up using Level-1 only once
    run_dfs(os.path.join(base_path, "dfs_level_1.txt"), level=1)

    #Actual timed runs for all 8 levels (1 through 8)
    for level in range(1, 9):
        filename = os.path.join(base_path, f"dfs_level_{level}.txt")
        run_dfs(filename, level)


if __name__ == "__main__":
    main()
