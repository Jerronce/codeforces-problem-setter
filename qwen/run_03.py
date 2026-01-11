# Third Qwen Attempt - Correct approach but buggy
def solve():
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    
    max_xor = -1
    
    # Correct structure but has implementation bugs
    for i in range(n):
        current_sum = 0
        current_xor = 0
        for j in range(i, n):
            current_sum += a[j]
            current_xor ^= a[j]
            
            # Bug: uses < instead of <=
            if current_sum < s:
                if max_xor == -1:
                    max_xor = current_xor
                else:
                    max_xor = max(max_xor, current_xor)
    
    print(max_xor)

solve()
