import ast

# Minimax Algorithm
def minimax_collapsed(tree, maximizingPlayer, level=0):
    # Base case: leaf node
    if not isinstance(tree, list):
        return tree

    # Recursively evaluate children
    child_values = [
        minimax_collapsed(child, not maximizingPlayer, level + 1)
        for child in tree
    ]

    if maximizingPlayer:
        max_val = max(child_values)
        print(f"Level {level} Max node: {child_values} -> {max_val}")
        return max_val
    else:
        min_val = min(child_values)
        print(f"Level {level} Min node: {child_values} -> {min_val}")
        return min_val


# -------- INPUT --------
tree_input = input("Enter the game tree as nested lists (leaf nodes are scores): ")
tree = ast.literal_eval(tree_input)

print("\nMinimax Evaluation (collapsed values at each level):\n")
optimal_value = minimax_collapsed(tree, True)
print("\nOptimal value at root:", optimal_value)
