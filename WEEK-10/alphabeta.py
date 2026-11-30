import math

print("Avith P Shetty, 1WN24CS056")
def max_value(node, tree, alpha, beta, path, pruned_branches):
    # Terminal test: if node is a leaf (integer utility value)
    
    if isinstance(node, int):
        return node, path

    v = -math.inf
    best_path = []
    children = tree[node]

    for i, child in enumerate(children):
        val, child_path = min_value(
            child, tree, alpha, beta, path + [child], pruned_branches
        )
        if val > v:
            v = val
            best_path = child_path

        # Pruning condition: v >= beta
        if v >= beta:
            # Record any remaining unvisited sibling branches as pruned
            for unvisited in children[i + 1 :]:
                pruned_branches.append(f"{node} -> {unvisited}")
            return v, best_path

        alpha = max(alpha, v)

    return v, best_path


def min_value(node, tree, alpha, beta, path, pruned_branches):
    # Terminal test: if node is a leaf (integer utility value)
    if isinstance(node, int):
        return node, path

    v = math.inf
    best_path = []
    children = tree[node]

    for i, child in enumerate(children):
        val, child_path = max_value(
            child, tree, alpha, beta, path + [child], pruned_branches
        )
        if val < v:
            v = val
            best_path = child_path

        # Pruning condition: v <= alpha
        if v <= alpha:
            # Record any remaining unvisited sibling branches as pruned
            for unvisited in children[i + 1 :]:
                pruned_branches.append(f"{node} -> {unvisited}")
            return v, best_path

        beta = min(beta, v)

    return v, best_path


def alpha_beta_search(root, tree):
    pruned_branches = []
    root_val, optimal_path = max_value(
        root, tree, -math.inf, math.inf, [root], pruned_branches
    )
    return root_val, optimal_path, pruned_branches


# Game Tree representation from Slide 4
# Levels: Root (MAX) -> B, C (MIN) -> D, E, F, G (MAX) -> Leaf values
game_tree = {
    "Root": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [10, 9],
    "E": [14, 18],
    "F": [5, 4],
    "G": [50, 3],
}

if __name__ == "__main__":
    value, path, pruned = alpha_beta_search("Root", game_tree)

    print(f"Optimal Value of Root Node (MAX): {value}")
    print(f"Optimal Path: {' -> '.join(map(str, path))}")
    print("Pruned Branches / Subtrees:")
    for branch in pruned:
        print(f"  - {branch}")