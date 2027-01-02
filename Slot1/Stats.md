# Slot 1 Stats: folder 6

Reached: 2 Jan, Section A 20 of 30 done (fill-in). Next: A21 to A30 as easy multiple choice, then B, then C. Long C problems, 0 of 10. The tables below are history and the weak list.

## Plan (2 Jan, latest; if Prompt.md and Stats.md clash, follow Stats.md)

- Today: folder 6 only. A21 to A30 easy multiple choice, then B (20 writes) and C (10 writes), 31 Dec style.
- From Mon 4 Jan: mix in other folders slowly (session table in Prompt.md). Next session number: 1.
- Levels: easy to start; gears per topic and per section (2 clean in a row up, 1 same, 0 down).
- Have some results already: folders 1, 3, 4, 5. None yet: folder 2.

## History (short)

|Date|Set|Clean|Partly|Missed|
|---|---|---|---|---|
|2 Jan|A fill-in, 20|4|9|7|
|31 Dec|A, 30|21|6|3|
|31 Dec|B, 20|4|12|4|
|31 Dec|C, 8|0|6|2|
|30 Dec|A, 30|22|1|7|

## Weak (teach or ask these early; add a one-line hook to new ones)

- 2 Jan (0): Jump Game 2, topological sort, house rob, merge K sorted lists, path in directed graph, coin ways, paths with obstacles
- 2 Jan (1): min squares, 0-1 knapsack, min path sum, min coins, rotting oranges, union-find, Dijkstra, Meeting Rooms II, count islands
- Writes scored 0 on 31 Dec: 0-1 knapsack, Dijkstra, unbounded knapsack, B negations, Jump Game 2, MST
- Running median (0, 31 Dec): the median lives on top of low
- Unbounded knapsack (0, 30 and 31 Dec): forwards reuses; check total weight fits
- Coin sum ways (0, 31 Dec): coins outside = combinations; amount outside = stairs
- Union-find (1, 30 and 31 Dec): same boss, do nothing
- Topological sort by hand (1, 31 Dec): pop, reduce followers, add whoever hits 0
- Min squares (1, 31 Dec): smallest earlier box + 1
- Max product subarray (1, 31 Dec): even negatives, take all (no zeros)
- Fractional knapsack (1, 31 Dec): cost pick low, value pick high
- Jump Game 2 (1, 31 Dec): scan the whole reach, then jump
- Palindrome with slicing (0, 30 Dec): s[::-1] == s
- Recheck later (clean on 30 Dec, missed before): tree height, prefix sum, connect ropes, 0-1 knapsack, count divisors
- BFS write (1, 31 Dec): loop is right now; dist = {start: 0}, return dist
- Graph dictionary: key = where you stand, value = places one road away
- Min squares (1/2, 25 Dec): [0]*(n+1); fewest means min(..., back + 1)
- Path in directed graph
- Range end is excluded (use n+1)
- Kadane starts at A[0]
- Interval merge: append the last block
- Inversions: inv += len(L) - i
- Sort key (x % 10, x): remainder decides first
- Heap calls: B negations, K-th largest, Meeting Rooms II

## Strong (clean 2 in a later session)

- Stairs jumps (31 Dec)
- Grid with a wall (31 Dec)
- DFS count groups (31 Dec)
- B negations (31 Dec)
- Connect ropes, 0-1 knapsack (31 Dec, multiple choice; writes still to practise)
- Frequency dictionary (26 and 28 Dec)
- Heap basics (26 and 28 Dec)
- Bracket matching with a stack (26 and 28 Dec)
- Rob line (28 and 29 Dec)
- Coin change (28 and 29 Dec)
- Next greater, monotonic stack (28 and 29 Dec)
- Variable window, at most k zeros (28 and 29 Dec)
- Dijkstra cheapest route (29 Dec)
- BFS counts roads, not places (29 Dec; BFS write still weak)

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