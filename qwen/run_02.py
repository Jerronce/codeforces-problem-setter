# Second Qwen Attempt - Trie-based optimization (premature)
def solve():
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Trie approach attempted but incomplete
    max_xor = -1
    for i in range(n):
        xor_val = a[i]
        if xor_val <= s:
            max_xor = max(max_xor, xor_val)
        for j in range(i+1, n):
            xor_val ^= a[j]
            # Missing proper sum tracking
            if max_xor == -1:
                max_xor = xor_val
            else:
                max_xor = max(max_xor, xor_val)
    
    print(max_xor)

solve()
