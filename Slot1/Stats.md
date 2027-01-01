# Slot 1 Stats: folder 6

Reached: 31 Dec A (30), B (20) and the 8 unwritten topics all done. Next: 1 Jan, new fill-in Section A, then B and C. Long C problems, 0 of 10. The tables below are history and the weak list.

## Plan (31 Dec, latest; if Prompt.md and Stats.md clash, follow Stats.md)

- Folder 6 only till 2 Jan. No mixing.
- 31 Dec: C = the 8 topics from A not yet written in B.
- 1 Jan onwards: A = 30 fill in the blank, no options. Three levels only, no easy: medium 2 key lines, medium-hard 3 or 4, hard the core loop. Start A at medium. Level per topic from what I could write in B or C. B and C stay blank page.
- Gears are for Section A only (after a full set; only clean answers count): above 70% (23+ of 30) = one level up; below 50% (14 or fewer) = one down; 15 to 22 = same. Medium is the floor, hard the top. An unfinished set does not move the gear.
- 2 Jan: final study day, same pattern. 3 Jan rest. 4 Jan folder 6 exam. Folder 5 exam 10 Jan.

## Fri 1 Jan set

- A (30, fill in the blank): 10 medium, 10 medium-hard, 10 hard.
- B (20, writes): 10 easy-medium, 10 medium.
- C (10, writes): 10 medium-hard. Weakest groups first.

|Folder 6 group|A|B|C|
|---|---|---|---|
|Heaps and greedy|6|4|2|
|DP 1D|4|3|1|
|DP 2D|3|2|1|
|Knapsack|4|3|1|
|BFS and DFS|4|3|1|
|Dijkstra|2|1|1|
|Topological sort|2|1|1|
|Union-find and MST|2|1|1|
|Interview and lab problems|3|2|1|

## Section A level

Current: medium (new fill-in Section A; the table below is the old multiple choice format).

|Date|Right of 30|Level of that set|Next level|
|---|---|---|---|
|30 Dec|22 (old mix)|easy-medium|easy-medium|
|31 Dec|21 (all folder 6)|easy-medium|easy-medium|

## Section A (31 Dec, all folder 6): 21 clean, 6 with help, 3 missed

|Q|Topic|Score|
|---|---|---|
|1|Heap: negate for largest|2|
|2|K-th largest heap|2|
|3|Greedy meetings|2|
|4|Connect ropes|2|
|5|B negations|2|
|6|Running median (new)|0|
|7|Assign mice to holes|2|
|8|Stairs jumps 1 and 3|2|
|9|House rob line|2|
|10|Min squares|1|
|11|Max product subarray (new)|1|
|12|Grid with wall|2|
|13|Min path sum|2|
|14|Triangle min path|2|
|15|0-1 knapsack|2|
|16|Unbounded knapsack|0|
|17|Coin sum: count ways|0|
|18|Fractional knapsack (new)|1|
|19|BFS distance|2|
|20|BFS key line|2|
|21|DFS count groups|2|
|22|Number of islands|2|
|23|Dijkstra|2|
|24|Dijkstra key line|2|
|25|Topological sort by hand|1|
|26|Topological sort key line|2|
|27|Union-find|1|
|28|MST (Minimum Spanning Tree)|2|
|29|Stocks II|2|
|30|Jump Game 2|1|

## Section A (30 Dec): 22 clean, 1 with help, 7 missed

|Q|Topic|Score|
|---|---|---|
|1|Connect ropes|2|
|2|Prefix sum|2|
|3|0-1 knapsack loop|2|
|4|Tree height|2|
|5|Union-find|1|
|6|Anti-diagonal|2|
|7|Stairs jumps 1 and 3|0|
|8|Min squares|2|
|9|BFS distance|2|
|10|Next greater|2|
|11|Grid min path|2|
|12|Count divisors|2|
|13|House rob|2|
|14|Coin change|2|
|15|XOR loner|2|
|16|Connect ropes repeat|2|
|17|Kadane all negative|2|
|18|Topological sort|0|
|19|Dijkstra|2|
|20|Greedy meetings|2|
|21|DFS count groups|0|
|22|K-th largest heap|2|
|23|String reverse and palindrome|0|
|24|Grid with blocked cell|0|
|25|Meeting rooms|2|
|26|Unbounded knapsack|0|
|27|B negations|0|
|28|Brackets|2|
|29|Mirror tree|2|
|30|Path in directed graph|2|

## Section A, Q12 to Q30 (29 Dec): 10 clean, 2 with help, 7 missed

|Q|Folder|Topic|Score|
|---|---|---|---|
|12|6|Grid DP: min path sum|1|
|13|6|Rob line|2|
|14|6|Coin change|2|
|15|5|Tree height counts nodes|0|
|16|6|BFS counts roads|2|
|17|1|Prefix sum with leading zero|0|
|18|1|Prefix sum again|2|
|19|6|Stairs with jumps 1 and 3|1|
|20|6|Min squares|2|
|21|6|Connect ropes cost|0|
|22|6|0-1 knapsack line|0|
|23|6|Knapsack: pick items|2|
|24|4|Next greater element|2|
|25|1|Sliding window, at most k zeros|2|
|26|5|Count divisors|0|
|27|6|Topological sort|2|
|28|6|Dijkstra|2|
|29|6|Union-find groups|0|
|30|6|Connect ropes repeat|0|

Round 1 total (Q1 to Q30): 18 clean, 2 with help, 10 missed. Coverage: folder 6: 17, folder 1: 6, folder 5: 3, folder 4: 3, folder 3: 1, folder 2: 0. Not asked this round: matrices, strings; greedy, DFS groups, running median. Side points to quiz: log n vs square root n limits (square root runs out near 10^14 in Python), sieve needs a box per number, prefix sum with and without leading zero.

## Section C (31 Dec): 8 topics not written in B, with skeletons: 0 clean, 6 partly, 2 missed

|Q|Topic|Score|Fix to remember|
|---|---|---|---|
|1|Last stone (two largest)|1|while; -heappop(h); return -h[0]|
|2|Assign mice to holes|1|max of abs difference|
|3|Triangle path|1|min(dp[j], dp[j+1]); return dp[0]|
|4|Fractional knapsack|1|take = min(w, W)|
|5|Jump Game 2|0|far = max(far, i + A[i]); at end, end = far|
|6|Max product subarray|1|keep max and min|
|7|MST|0|sorted(roads); total += cost|
|8|Running median|1|median is -low[0]|

## Section B, writes (31 Dec, B1 to B20, full set): 4 clean, 12 partly, 4 missed

|Q|Topic|Score|Fix to remember|
|---|---|---|---|
|1|Stairs|2|range end is excluded; check i - j >= 0|
|2|House rob|2||
|3|Coin change|1|return -1 if still inf|
|4|Min squares|1|j += 1 inside while; return outside for|
|5|Grid min path|2||
|6|0-1 knapsack|0|items outside; box = room; max, not +=|
|7|Connect ropes|2||
|8|K largest|1|-heappop(h); append needs heapify|
|9|BFS|1|dist = {start: 0}; return dist|
|10|Dijkstra|0|heap; d + w; compare dist[v]|
|11|Topological sort|1|+= 1 to count, -= 1 to finish|
|12|Union-find (skeleton)|1|climb until you are your own boss|
|13|Unbounded knapsack|0|B6 with the room loop forwards|
|14|Coin sum ways|1|dp[i - coin]; start at coin|
|15|Meeting rooms greedy|1|key=; s >= end; end = e|
|16|DFS count groups|1|seen outside; mark; loop g[n]|
|17|Grid paths with walls|1|range(m), range(n); start box = 1|
|18|Stocks II|1|only climbs; +=|
|19|B negations|0|heapify; pop, flip, push; sum|
|20|Number of islands|1|call sink(r, c)|

## Section B, writes (30 Dec, B1 to B11): 3 clean, 4 partly, 4 missed or shown

|Q|Topic|Score|Fix to remember|
|---|---|---|---|
|1|Stairs|1|count ways: dp[i] += dp[i-way]|
|2|House rob|1|range(2, len); dp[i-2]; dp[-1]|
|3|Coin change|2||
|4|Min squares|2||
|5|Grid min path|2||
|6|0-1 knapsack|1|box = room; items outside; room backwards|
|7|Connect ropes|1|while len(ropes) > 1|
|8|K largest|0|negate in a list; pop k times|
|9|BFS|0|pop, neighbours, new?, mark, append|
|10|Dijkstra|0|shown|
|11|Topological sort|0|shown|

## Section B, writes (29 Dec, B1 to B8): 1 clean, 7 partly

|Q|Topic|Score|Fix to remember|
|---|---|---|---|
|1|Stairs|1|dp[0] = 1; add dp[i-j]|
|2|House rob|1|set dp[1]; range(2, len); return dp[-1]|
|3|Coin change|1|inf, dp[0] = 0, min, return -1|
|4|Min squares|1|j += 1 inside while|
|5|Grid DP|2|clean, written in place|
|6|0-1 knapsack (first time writing)|1|items outside; room backwards; + val[i]|
|7|Connect ropes|1|heapify returns None; len(ropes) > 1; push a + b|
|8|K largest with negation|1|h = []; range(k)|

29 Dec counts up to B8; B9 (BFS) was presented when I stopped, so it is not counted. Next round restarts at B1. Not written yet: B9 BFS, B10 Dijkstra, B11 topological sort, B12 union-find, B13 tree height, B14 count divisors, B15 next greater, B16 brackets, B17 frequency dictionary, B18 prefix sum, B19 sliding window, B20 Kadane.

## Section A, book round (28 Dec)

|Q|Pattern|Topic|Score|
|---|---|---|---|
|1|P02|Prefix sum: pre[r+1] - pre[l]|0|
|2|P05|Kadane starts from a real element|2|
|3|P42|Rob: skip or take line|2|
|4|P37|Tree height counts nodes, not edges|0|
|5|P35|Monotonic stack: next greater|2|
|6|P07|Variable window|2|
|7|P44|Coin change: start at infinity|2|
|8|P46|BFS: count roads, not places|0|
|9|P17|Frequency dictionary|2|
|10|P41|Heap: negate for largest|2|
|11|P34|Stack: bracket order|2|

## Section B (28 Dec)

|Q|Topic|Score|Note|
|---|---|---|---|
|1|BFS fewest roads on a dictionary graph|1|right idea; loop g[u], not the place number|
|cousin|Dijkstra with heapq (seen, then typed roughly)|not scored|heappop(h); for v, w in g[u]|

## Section counts

|Section|Items in it|Cap|
|---|---|---|
|A|0|30|
|B|0|20|
|C|0|10|

## In the exam part (ask as fresh variations, multiple choice, light on calculation)

|#|Item|Last score (26 Dec, latest)|
|---|---|---|
|A1|Stairs: add the earlier boxes|2|
|A2|Min squares: jump back by j*j|1|
|A3|Coin change: try each coin, dp[i-c]|0|
|A4|Rob: skip or take line|1|
|A5|Rob: dp[1] is max of first two|2|
|A6|Rob: time complexity O(n)|2|
|A7|Rob: find the dp[i-1] bug|2|
|A8|Two rows: house[i] = max of the column|1|
|A9|Rob: write-the-line, as find the error (weak)|0|
|A10|Rob: one house only, dp[1] does not exist (shown, not asked)|not asked|
|A11|Stairs with jumps 1 and 3: order matters, ways[4] = ways[3] + ways[1]|1|
|A12|DP fill order: dp[0] is given, smaller boxes are filled first|not asked|
|A13|Max by hand starts at 0 for positive numbers; Python max() needs no start|not asked|
|A14|Heap: smallest comes out first|2|
|A15|Greedy: meeting that ends earliest|2|
|A16|Grid DP: min of above and left, plus cell|2|
|A17|Knapsack: skip or take, using room|1|
|A18|Graph DFS: count groups|2|
|A19|BFS: fewest roads, count edges not places|1|
|A20|Dijkstra: cheapest route, not fewest roads|2|
|A21|Topological sort: allowed order|2|
|A22|Union-find: groups after joins|2|
|A23|Sliding window: add incoming, drop outgoing|2|
|A24|Stack: matching brackets|2|
|A25|Monotonic stack: next greater (weak)|0|
|A26|Hashing: count with a dictionary|2|
|A27|Primes: check up to square root|2|
|A28|Tree height: 1 + taller child (weak)|0|

Rule: everything discussed in a sitting, side points included, becomes a quiz item next sitting (A until 30, then B, then C).

## Teaching sessions done

- S1 (in progress): quizzes 4/4, small writes 1/3, long problems 0/2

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

## Weak (teach or ask these early; add a one-line hook to new ones)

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
- 26 Dec, sitting 1: Section A 3 of 3 with help; S1 quizzes 4 of 4; small write 1 of 3 (column max with help, last line missed). Stopped, tired.
- 26 Dec, sitting 2: A1 to A6 repeated, then 15 new items (A14 to A28), one easy quiz on each remaining starred topic. A7 was asked but not answered.
- 26 Dec: started the 50-question book round; Q1 (find the error, running maximum) correct, Q2 (prefix sums) not answered. Stopped to start fresh.
- 28 Dec: Section A book round, 8 of 11 correct. Stopped by choice to avoid burnout.
- 28 Dec, later: Section B started (B1 done, B2 asked). Stopped by choice.
- 29 Dec: Section A Q12 to Q30, round 1 complete. Felt like giving up around Q23-24 and finished anyway.
- 29 Dec, later: Section B B1 to B8. Stopped tired when B9 (BFS) was presented.
- 30 Dec: set Section A rules (30 daily; from 31 Dec mix follows performance and level moves by score).
- 30 Dec, sitting 1: Section A 30 of 30, 22 right.
- 30 Dec, sitting 2: Section B B1 to B11. Stopped, tired.
- 31 Dec, sitting 1: Section A 30 of 30, all folder 6, 21 clean. Milestone: every folder 6 topic covered in one sitting.
- 31 Dec, sitting 2: Section B B1 to B20, first full set. 4 clean. Stamina ran out at the end.
- 31 Dec, sitting 3: the 8 unwritten topics. Finished all of them while very tired.