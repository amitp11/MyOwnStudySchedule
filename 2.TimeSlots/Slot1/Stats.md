# Slot 1 Stats: folder 6

Resume: S1 (DP on one index), recall done on 25 Dec; next is Section A, quiz 1 of 4. Start with a quick cold recheck of stairs, min squares, coin change. From 30 Dec (cold test with the exam-week prompt): do not restart at A question 1; go to long problems, Weak first, then patterns not yet Strong.

|Round|A (of 30)|B (of 20)|C (of 10)|
|---|---|---|---|
|1|0|0|0|

## Sessions

|#|Topic|A|B|C|Done on|
|---|---|---|---|---|---|
|S1|DP on one index|0/4|0/3|0/2||
|S2|Heap and greedy|0/4|0/3|0/2||
|S3|Grid DP and knapsack|0/4|0/3|0/2||
|S4|Graph DFS and BFS|0/4|0/3|0/2||
|S5|Shortest path, topological sort, union-find|0/4|0/3|0/2||
|S6|Window, primes, hashing, stack, trees|0/5|0/5|0/2||

## Patterns to cover (mark A, B, C with scores)

- ⭐ P07 · Variable window / same-direction two pointers (5 problems)
- ⭐ P12 · Divisors and primes (9 problems)
- ⭐ P17 · Frequency map and set (10 problems)
- ⭐ P23 · Sort, then greedy sweep (9 problems)
- ⭐ P35 · Monotonic stack (6 problems)
- ⭐ P37 · Tree recursion (14 problems)
- ⭐ P41 · Heap (top-K, merge, two heaps) (13 problems)
- ⭐ P42 · DP on one index (11 problems)
- ⭐ P43 · DP on a grid (3 problems)
- ⭐ P44 · DP: knapsack and choices (13 problems)
- ⭐ P45 · Graph DFS and components (8 problems)
- ⭐ P46 · BFS for shortest steps (5 problems)
- ⭐ P47 · Dijkstra (weighted shortest path) (1 problems)
- ⭐ P48 · Topological sort (2 problems)
- ⭐ P49 · MST and union-find (4 problems)

## Weak (ask first; add a one-line hook to new ones)

- Stairs 1/2/3 (1/2, 25 Dec): jump sizes go in an inner loop; ways[i] += ways[i-jump]; ways[0] = 1
- Min squares (1/2, 25 Dec): [0]*(n+1); fewest means min(..., back + 1)
- Coin change (1/2, 25 Dec): fill with inf, dp[0] = 0, still inf means return -1
- Grid with blocked cells
- Heap calls: connect ropes, B negations, K-th largest, Meeting Rooms II
- Path in directed graph
- Range end is excluded (use n+1)
- Divisors with < vs <= (print the count, not i)
- Kadane starts at A[0]
- Sum l..r = pre[r+1] - pre[l]
- At most K zeros: shrink while zeros > K
- Interval merge: append the last block
- Inversions: inv += len(L) - i
- Sort key (x % 10, x): remainder decides first

## Strong (clean 2 in a later session)

- none yet

## Problems asked in C (name, score, date)

- none yet

## Problem pool

- 6.1.1.Intro: Q1. Connect ropes; Q2. Build a Heap; Q3. Heap Queries; AQ1. Minimum largest element; AQ2. Misha and Candies; AQ3. Maximum array sum after B negations
- 6.1.2.HeapSort_&_Greedy: Q1. Seats; Q2. Running Median; Q3. Finish Maximum Jobs; AQ1. Assign Mice to Holes; AQ2. Another Coin Problem
- 6.1.3.Lab_on_Heap: Q1. Distribute Candy; Q2. Merge K Sorted Lists; Q3. Ath largest element; Q4. Flipkart's Challenge in Effective Inventory Management; AQ1. Product of 3; AQ2. Kth Smallest Element in a Sorted Matrix
- 6.2.Lab_on_Interview_Prob: Q1. Shaggy and distances; Q2. K Places Apart; Q3. Meeting Rooms II; Q4. Minimum Window Substring
- 6.3.DP_1D: Q1. Stairs; Q2. Minimum Number of Squares; Q3. Fibonacci Number; AQ1. Max Product Subarray; AQ2. Maximum Sum Value
- 6.4.DP_2D: Q1. Unique Paths in a Grid; Q2. Unique Binary Search Trees II; Q3. Max Sum Without Adjacent Elements; Q4. N digit numbers; AQ1. Max Rectangle in Binary Matrix; AQ2. Min Sum Path in Matrix; AQ3. Min Sum Path in Triangle; AQ4. Intersecting Chords in a Circle
- 6.5.DP_Knapsack_Day1: Q1. 0-1 Knapsack; Q2. Unbounded Knapsack; Q3. Fractional Knapsack; AQ1. Tushar's Birthday Party; AQ2. Ways to send the signal; AQ3. Buying Candies
- 6.5.DP_Knapsack_Day2: Q1. Coin Sum Infinite; Q2. Cutting a Rod; Q3. 0-1 Knapsack II; AQ1. Distinct Subsequences; AQ2. Let's Party; AQ3. Length of Longest Fibonacci Subsequence
- 6.6.Graphs_Day1: Q1. Cycle in Directed Graph; Q2. Path in Directed Graph; Q3. Connected Components in an Undirected Graph; AQ1. First Depth First Search; AQ2. Maximum Depth
- 6.6.Graphs_Day2: Q1. Commutable Islands; Q2. Rotten Oranges; Q3. Construction Cost; AQ1. Capture Regions on Board; AQ2. Black Shapes; AQ3. Knight On Chess Board; AQ4. Damaged Roads; AQ5. Edge in MST
- 6.7.Dijkstra_and_Topologic: Q1. Possibility of Finishing; Q2. Dijkstra; Q3. Another BFS; Q4. Topological Sort; AQ1. Ways to Decode; AQ2. Largest Distance between nodes of a Tree; AQ3. Flip Array; AQ4. Perfect Numbers
- 6.8.Interview_Labs: Q1. Best Time to Buy and Sell Stocks II; Q2. Shortest Distance in a Maze; Q3. Number of islands; Q4. Jump Game 2; AQ1. Valid Path

On 1 Jan: copy the Weak items into the archived DSA stats.

## Log

- 25 Dec: trial, S1 recall only (stairs 1, min squares 1, coin change 1). Stopped by choice.