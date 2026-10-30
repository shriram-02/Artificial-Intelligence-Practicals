
# A4: Adversarial Search with Alpha-Beta Pruning

import math

# Minimax Algorithm with Alpha-Beta Pruning
def alpha_beta(depth, node_index, maximizing_player,
               values, alpha, beta, max_depth):

    if depth == max_depth:
        return values[node_index]

    if maximizing_player:
        best = -math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                False,
                values,
                alpha,
                beta,
                max_depth
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Branch Pruned at Depth:", depth)
                break

        return best

    else:
        best = math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node_index * 2 + i,
                True,
                values,
                alpha,
                beta,
                max_depth
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print("Branch Pruned at Depth:", depth)
                break

        return best


# Leaf node values
values = [3, 5, 6, 9, 1, 2, 0, -1]

max_depth = 3

print("Leaf Node Values:", values)

# Perform Alpha-Beta Pruning
optimal_value = alpha_beta(
    0,
    0,
    True,
    values,
    -math.inf,
    math.inf,
    max_depth
)

print("\nOptimal Value:", optimal_value)
print("Alpha-Beta Pruning Completed Successfully!")
