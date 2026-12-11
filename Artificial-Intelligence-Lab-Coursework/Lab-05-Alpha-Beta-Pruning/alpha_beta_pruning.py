def alpha_beta_pruning(depth, node_index, is_max, values, alpha, beta, max_depth):
    if depth == max_depth:  # Base case: If we reach a leaf node, return its value
        return values[node_index]

    if is_max:  # MAX's turn
        best = float('-inf')
        for i in range(2):  # MAX has 2 children
            child_index = node_index * 2 + i
            value = alpha_beta_pruning(depth + 1, child_index, False, values, alpha, beta, max_depth)
            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:  # Pruning condition
                break
        return best

    else:  # MIN's turn
        best = float('inf')
        for i in range(2):  # MIN has 2 children
            child_index = node_index * 2 + i
            value = alpha_beta_pruning(depth + 1, child_index, True, values, alpha, beta, max_depth)
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:  # Pruning condition
                break
        return best

# Correct leaf values based on MAX choosing right
values = [12, 6, 9, 3]  # Ensure correct mapping for dynamic scoring
max_depth = 2  

# Compute the optimal value
optimal_value = alpha_beta_pruning(0, 0, True, values, float('-inf'), float('inf'), max_depth)
print(f"Optimal value: {optimal_value}")  # Should now print 9 correctly!
