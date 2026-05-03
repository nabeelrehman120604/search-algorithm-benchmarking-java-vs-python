import heapq
import time
import os
import math

class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n + 1)]
        self.coords = [[0.0, 0.0] for _ in range(n + 1)]

    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def set_coords(self, u, x, y):
        self.coords[u] = [x, y]

    def heuristic(self, u, goal):
        dx = self.coords[u][0] - self.coords[goal][0]
        dy = self.coords[u][1] - self.coords[goal][1]
        return math.sqrt(dx*dx + dy*dy)

    def a_star(self, start, goal):
        g_score = [float('inf')] * (self.n + 1)
        g_score[start] = 0
        visited = [False] * (self.n + 1)

        heap = []
        heapq.heappush(heap, (self.heuristic(start, goal), start))

        while heap:
            f, u = heapq.heappop(heap)
            if visited[u]:
                continue
            visited[u] = True
            if u == goal:
                break
            for v, w in self.adj[u]:
                tentative_g = g_score[u] + w
                if tentative_g < g_score[v]:
                    g_score[v] = tentative_g
                    heapq.heappush(heap, (tentative_g + self.heuristic(v, goal), v))

def run_astar(filename, level, iterations=10):
    with open(filename, 'r') as f:
        n, m = map(int, f.readline().split())
        graph = Graph(n)
        for _ in range(m):
            u, v, w = map(int, f.readline().split())
            graph.add_edge(u, v, w)
        for i in range(1, n + 1):
            x, y = map(float, f.readline().split())
            graph.set_coords(i, x, y)

    # Dummy warm-up
    graph.a_star(1, n)

    # Timed iterations
    times = []
    for _ in range(iterations):
        start = time.perf_counter_ns()
        graph.a_star(1, n)
        end = time.perf_counter_ns()
        times.append((end - start) / 1_000_000)

    avg = sum(times) / iterations
    std = (sum((t - avg) ** 2 for t in times) / iterations) ** 0.5

    print(f"Level {level} -> Nodes: {n}, Edges: {m}, Avg Time: {avg:.3f} ms, StdDev: {std:.3f} ms")

def main():
    base_path = "A-star search dataset/"
    iterations = 10

    # Dummy warm-up for Level 1
    run_astar(os.path.join(base_path, "astar_level_1.txt"), level=1, iterations=1)

    # Timed runs for Levels 1–8
    for level in range(1, 9):
        filename = os.path.join(base_path, f"astar_level_{level}.txt")
        run_astar(filename, level, iterations)

if __name__ == "__main__":
    main()