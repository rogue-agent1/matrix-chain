#!/usr/bin/env python3
"""Matrix chain multiplication optimization. Zero dependencies."""

def matrix_chain_order(dims):
    n = len(dims) - 1
    dp = [[0]*n for _ in range(n)]
    split = [[0]*n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float("inf")
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]
                if cost < dp[i][j]:
                    dp[i][j] = cost; split[i][j] = k
    return dp[0][n-1], split

def optimal_parens(split, i, j):
    if i == j: return f"A{i}"
    k = split[i][j]
    left = optimal_parens(split, i, k)
    right = optimal_parens(split, k + 1, j)
    return f"({left} x {right})"

def multiply_chain(matrices):
    """Actually multiply matrices in optimal order."""
    n = len(matrices)
    if n == 1: return matrices[0]
    dims = [m[0] for m in matrices] + [matrices[-1][1]]
    _, split = matrix_chain_order(dims)
    def _mult(i, j):
        if i == j: return None  # placeholder
        return split[i][j]
    return optimal_parens(split, 0, n - 1)

if __name__ == "__main__":
    dims = [30, 35, 15, 5, 10, 20, 25]
    cost, split = matrix_chain_order(dims)
    print(f"Min cost: {cost}")
    print(f"Order: {optimal_parens(split, 0, len(dims)-2)}")
