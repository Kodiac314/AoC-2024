# AoC 2024

## Day 1

Part 1: Match up lists
- O(n log n) 23 ms

Part 2: Product of frequencies
- O(n) 18 ms

## Day 2

Part 1: Gradually inc/decreasing reports
- O(n) per line 28 ms

Part 2: Allow one removal
- O(3*n) per line 31 ms

## Day 3

Part 1: Parse corrupted multiplications
- O(n) per line 23 ms

Part 2: Parse more commands
- O(n) 27 ms

## Day 4

Part 1: Word Search XMAS
- O(4 * mn) 32 ms

Part 2: Search for X of MAS
- O(mn) 48 ms

## Day 5

Part 1: Valid page orderings
- O(rules) + O(n ^ 2) per line 35 ms

Part 2: Fix invalid orderings
- O(rules) + O(n) 51 ms

## Day 6

Part 1: Find cells visited by path
- Track seen with \[m\]\[n\]uint4
- O(mn) 42 ms

Part 2: Add obstacle to form loop
- O(mn * mn)
- Brute force all cells:       65,842 ms
- Only cells on original path: 16,200 ms
- Better scope-management:      5,843 ms
