TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
visited = {"minimax": 0, "alphabeta": 0}

def minimax(node, is_max):
    if isinstance(node, int):
        visited["minimax"] += 1
        return node
    return (max if is_max else min)(minimax(c, not is_max) for c in node)

def alphabeta(node, is_max, alpha=float("-inf"), beta=float("inf")):
    if isinstance(node, int):
        visited["alphabeta"] += 1
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        value = alphabeta(child, not is_max, alpha, beta)
        if is_max:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            break  # prune
    return best

print("Minimax value:", minimax(TREE, True))
print("Alpha-Beta value:", alphabeta(TREE, True))
print("Leaves visited:", visited)
