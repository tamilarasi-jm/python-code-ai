import ast
import heapq

def greedy_bfs(graph, start, goal, heuristic):
    queue = [(heuristic[start], [start])]
    visited = set()

    while queue:
        h_val, path = heapq.heappop(queue)
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            print(f"Expanding node {node} with heuristic {h_val}")

            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    heapq.heappush(queue, (heuristic[neighbor], path + [neighbor]))

    return None


graph = ast.literal_eval(input("Enter graph: "))
heuristic = ast.literal_eval(input("Enter heuristic: "))
start = input("Enter start node: ")
goal = input("Enter goal node: ")

path = greedy_bfs(graph, start, goal, heuristic)

if path:
    print("Path found:", " -> ".join(path))
else:
    print("No path found")
