# AoC 2024


## Day 1

### Part 1: Match up lists
Sort both lists, sum absolute difference.
- O(n log n) 23 ms

### Part 2: Product of frequencies
Count frequencies in both lists, sum the products of frequencies and value.
- O(n) 18 ms



## Day 2

### Part 1: Gradually inc/decreasing reports
Use all(a < b) or all(a > b) to find increasing or decreasing. Take max(a - b) or max(b - a) for largest gap. 
- O(n) per line 28 ms

### Part 2: Allow one removal
At first failing gap, test removing value immediately before or after.
- O(3*n) per line 31 ms



## Day 3

### Part 1: Parse corrupted multiplications
Use try/except after each "mul(" instance.
- O(n) per line 23 ms

### Part 2: Parse more commands
Parse lines with buffer of characters. Use allow\[char] for which characters can come next.
Clear buffer once command is invalidated.
Try to execute instructions in buffer when ")" is read.
- O(n) 27 ms



## Day 4

### Part 1: Word Search XMAS
Iterate over rows, cols, and both diagnols. Check forwards (XMAS) and backwards (SAMX) in the same pass.
- O(4 * mn) 32 ms

### Part 2: Search for X of MAS
Ignore outler layer. At each A, check if both diagnols make MAS or SAM.
- O(mn) 48 ms



## Day 5

### Part 1: Valid page orderings
Build adjacency list. Parse pages in order, check if any adj\[page] already seen.
- O(rules) + O(pages ^ 2) per line 35 ms

### Part 2: Fix invalid orderings
Build local adjacency list and indegree, run topo sort until middle element is found.
- O(rules) + O(V + E) 51 ms



## Day 6

### Part 1: Find cells visited by path
Step through the guard's walk. Track seen states with \[m][n]uint4, for each direction guard could be facing
- O(mn) 42 ms

### Part 2: Add obstacle to form loop
Try adding all new cells to obstacle set
- O(mn * mn) 65,842 ms

Only add cells from the original path:
- O(path * mn) 16,200 ms

Better scope-management. Pass local obstacles rather than changing const global OBSTACLES
- O(path * mn) 5,843 ms



## Day 7

### Part 1: Add + or * operators
Bitmask up to (1 << (n-1)) for + or * operators
- O(2 ^ n) per line 411 ms

### Part 2: Additional || concatenate operator
Brute force states with mask
- Check O(2^n) then O(3^n) after
- Prune if greater than target
- O(3 ^ n) per line 37,627 ms

Switch mask to dfs, avoids recalculating intermediate values
- O(3 ^ n) per line 2,391 ms



## Day 8

### Part 1:

### Part 2: