from matrix_chain import matrix_chain_order, optimal_parens
dims = [30, 35, 15, 5, 10, 20, 25]
cost, split = matrix_chain_order(dims)
assert cost == 15125
parens = optimal_parens(split, 0, 5)
assert "x" in parens
# Simple case: 2 matrices
cost2, _ = matrix_chain_order([10, 20, 30])
assert cost2 == 6000
# Single matrix
cost1, _ = matrix_chain_order([5, 10])
assert cost1 == 0
print("matrix_chain tests passed")
