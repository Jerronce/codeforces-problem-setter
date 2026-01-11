def solve():
    n, s = map(int, input().split())
    a = list(map(int, input().split()))
    
    max_xor = -1
    
    # Check all contiguous subarrays
    for i in range(n):
        current_sum = 0
        current_xor = 0
        for j in range(i, n):
            current_sum += a[j]
            current_xor ^= a[j]
            
            # If sum is within constraint, update max_xor
            if current_sum <= s:
                if max_xor == -1:
                    max_xor = current_xor
                else:
                    max_xor = max(max_xor, current_xor)
    
    print(max_xor)

solve()
