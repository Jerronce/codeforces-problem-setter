# Solution Explanation: Maximum Subarray XOR with Sum Constraint

## Algorithm Overview

The solution uses a brute force approach to enumerate all contiguous subarrays and check the constraint.

## Detailed Explanation

### Step 1: Read Input
```
n, s = map(int, input().split())
a = list(map(int, input().split()))
```
Read the array size `n`, sum constraint `s`, and the array `a`.

### Step 2: Initialize Result
```
max_xor = -1
```
Initialize `max_xor` to -1 to handle the case where no valid subarray exists.

### Step 3: Enumerate All Subarrays
Use nested loops:
- Outer loop: starting index `i` from 0 to n-1
- Inner loop: ending index `j` from i to n-1

### Step 4: Calculate Sum and XOR for Each Subarray
For each subarray [i, j]:
- Maintain `current_sum` by adding a[j]
- Maintain `current_xor` by XORing with a[j]

### Step 5: Check Constraint and Update Answer
If `current_sum <= s`:
- Update `max_xor` with the maximum of current `max_xor` and `current_xor`

## Time Complexity
- **O(n²)** - We check all O(n²) subarrays, and for each we do O(1) operations

## Space Complexity
- **O(n)** - To store the input array

## Edge Cases Handled
1. **No valid subarray**: Returns -1 if all subarrays have sum > S
2. **Negative sums**: Works correctly with negative constraint values
3. **Single element subarrays**: Always checked and considered
4. **Negative array elements**: Properly handled in both sum and XOR calculations

## Example Walkthrough

Input:
```
3 10
2 3 5
```

Subarrays:
- [2]: sum=2, xor=2, valid ✓
- [2,3]: sum=5, xor=2^3=1, valid ✓
- [2,3,5]: sum=10, xor=2^3^5=4, valid ✓
- [3]: sum=3, xor=3, valid ✓
- [3,5]: sum=8, xor=3^5=6, valid ✓
- [5]: sum=5, xor=5, valid ✓

Maximum XOR = 6 (from [3,5])

