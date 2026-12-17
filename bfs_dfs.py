from collections import deque

# Student Name: Shantal Marie Regidor
# Unique letters: S, H, A, N, T, L, M, R, I, E, G, D, O
graph = {
    'S': ['H', 'A'],
    'H': ['N', 'T'],
    'A': ['L', 'M'],
    'N': ['R', 'I'],
    'T': ['E', 'G'],
    'L': ['D', 'O'],
    'M': [],
    'R': [],
    'I': [],
    'E': [],
    'G': [],
    'D': [],
    'O': []
}

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order

def dfs(graph, start, visited=None, traversal_order=None):
    if visited is None:
        visited = set()
    if traversal_order is None:
        traversal_order = []

    visited.add(start)
    traversal_order.append(start)

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited, traversal_order)

    return traversal_order

if __name__ == "__main__":
    start_node = 'S'
    print("BFS Traversal:", " -> ".join(bfs(graph, start_node)))
    print("DFS Traversal:", " -> ".join(dfs(graph, start_node)))