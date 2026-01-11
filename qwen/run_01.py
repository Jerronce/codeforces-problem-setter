# First Qwen Attempt - Greedy approach (fails)
def solve():
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Incorrect greedy approach
    max_xor = 0
    for i in range(n):
        if a[i] <= s:
            max_xor = max(max_xor, a[i])
    
    print(max_xor)

solve()
