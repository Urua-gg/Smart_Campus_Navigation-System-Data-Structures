from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)

    def bfs(self, start, goal):
        visited = set()
        queue = deque([(start, [start])])

        while queue:
            node, path = queue.popleft()

            if node == goal:
                return path

            if node not in visited:
                visited.add(node)

                for neighbor in self.graph.get(node, []):
                    queue.append((neighbor, path + [neighbor]))

        return None