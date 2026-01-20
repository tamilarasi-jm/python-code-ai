def dls(tree, node, goal, depth, path):
    path.append(node)

    if node == goal:
        return path

    if depth == 0:
        return None

    for child in tree.get(node, []):
        if child not in path:
            result = dls(tree, child, goal, depth - 1, path.copy())
            if result:
                return result

    return None


def ids(tree, start, goal, max_depth):
    for depth in range(max_depth):
        print(f"Depth limit: {depth}")
        result = dls(tree, start, goal, depth, [])
        if result:
            return result
    return None


tree = eval(input("Enter tree: "))
start = input("Enter start: ")
goal = input("Enter goal: ")

path = ids(tree, start, goal, 10)

if path:
    print("Path:", " -> ".join(path))
else:
    print("No path found")
