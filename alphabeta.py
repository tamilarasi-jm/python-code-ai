import ast

def alphabeta(node, depth, alpha, beta, maximizingPlayer):
    # Leaf node
    if isinstance(node, int):
        return node

    if maximizingPlayer:
        maxEval = float('-inf')
        for child in node:
            eval = alphabeta(child, depth + 1, alpha, beta, False)
            maxEval = max(maxEval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # PRUNE
        return maxEval

    else:
        minEval = float('inf')
        for child in node:
            eval = alphabeta(child, depth + 1, alpha, beta, True)
            minEval = min(minEval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break  # PRUNE
        return minEval


# -------- INPUT --------
tree_input = input("Enter the game tree as nested list: ")
tree = ast.literal_eval(tree_input)

result = alphabeta(tree, 0, float('-inf'), float('inf'), True)
print("Optimal value at root:", result)
