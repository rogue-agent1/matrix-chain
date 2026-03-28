#!/usr/bin/env python3
"""Matrix chain multiplication — minimum scalar multiplications."""
import sys
def mcm(dims):
    n=len(dims)-1; dp=[[0]*n for _ in range(n)]; split=[[0]*n for _ in range(n)]
    for length in range(2,n+1):
        for i in range(n-length+1):
            j=i+length-1; dp[i][j]=float("inf")
            for k in range(i,j):
                cost=dp[i][k]+dp[k+1][j]+dims[i]*dims[k+1]*dims[j+1]
                if cost<dp[i][j]: dp[i][j]=cost; split[i][j]=k
    return dp[0][n-1], split
def parenthesize(split, i, j, names=None):
    if i==j: return names[i] if names else f"M{i}"
    k=split[i][j]
    left=parenthesize(split,i,k,names); right=parenthesize(split,k+1,j,names)
    return f"({left} × {right})"
def cli():
    dims=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else [30,35,15,5,10,20,25]
    n=len(dims)-1; cost,split=mcm(dims)
    names=[f"M{i}({dims[i]}×{dims[i+1]})" for i in range(n)]
    print(f"  Matrices: {n}")
    print(f"  Dimensions: {dims}")
    print(f"  Min multiplications: {cost}")
    print(f"  Optimal order: {parenthesize(split,0,n-1)}")
if __name__=="__main__": cli()
