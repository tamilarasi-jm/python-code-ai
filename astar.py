import ast
import heapq

def a_star(graph, start, goal, heuristic):
    queue = [(heuristic[start], 0, [start])]
    visited = set()

    while queue:
        f, g, path = heapq.heappop(queue)
        node = path[-1]

        if node == goal:
            return path, g

        if node not in visited:
            visited.add(node)
            print(f"Expanding {node} with g={g}, h={heuristic[node]}, f={f}")

            for neighbor, cost in graph.get(node, {}).items():
                if neighbor not in visited:
                    g_new = g + cost
                    f_new = g_new + heuristic[neighbor]
                    heapq.heappush(queue, (f_new, g_new, path + [neighbor]))

    return None, None


graph = ast.literal_eval(input("Enter graph: "))
heuristic = ast.literal_eval(input("Enter heuristic: "))
start = input("Enter start node: ")
goal = input("Enter goal node: ")

path, cost = a_star(graph, start, goal, heuristic)

if path:
    print("Path:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found")
