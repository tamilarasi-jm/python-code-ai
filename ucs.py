import ast
import heapq

def ucs(graph, start, goal):
    queue = [(0, [start])]
    visited = set()

    while queue:
        cost, path = heapq.heappop(queue)
        node = path[-1]

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)
            print(f"Expanding node {node} with cost {cost}")

            for neighbor, edge_cost in graph.get(node, {}).items():
                if neighbor not in visited:
                    heapq.heappush(queue, (cost + edge_cost, path + [neighbor]))

    return None, None


graph = ast.literal_eval(input("Enter graph: "))
start = input("Enter start node: ")
goal = input("Enter goal node: ")

path, cost = ucs(graph, start, goal)

if path:
    print("Least-cost path:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found")
