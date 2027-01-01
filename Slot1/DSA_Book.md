# DSA Book (Slot 1)

⭐ = used in folder 6. Each pattern: Spot it, Start it, Write it, Twist it.

## Chapter 0. Rules that apply everywhere

### 0: Spot it
#### Step 0: strip the story (30 seconds)
1. Replace every name (Ram, Shyam, Reshma) with A, B, C or 'the array'.
2. Underline the QUESTION: what must you return? (one value, a count, a yes/no, all arrangements, an order)
3. Write the size limit next to it (table below). It tells you how fast the solution must be.

#### Size limit tells you the speed

| Limit | What it means |
|---|---|
| n <= 10 to 20 | try everything: backtracking / subsets (2^n) |
| n <= 500 to 1000 | O(n^2) is fine: DP table, nested loops, pairs |
| n <= 10^5 | needs O(n log n) or O(n): sort, heap, binary search, hash map, window, prefix |
| n up to 10^9 or more | math: loop up to sqrt(n), binary search on the answer, fast power, gcd |
| 'modulo 10^9+7' appears | answers are huge: apply % at every multiply; DP counts or combinatorics |

#### Words in the question -> pattern

| If you read | Think |
|---|---|
| all possible / generate all / print all | P29 |
| number of ways | P42, P44 (P13 if modulo) |
| minimum number of moves / steps / minutes | P46 |
| shortest path with weights | P47 |
| sorted array, O(log n) | P26 (pairs: P08) |
| kth largest / smallest / top K | P41, P24, P26 |
| subarray with sum K | P19 if negatives, P07 if all positive, P06 if fixed length |
| in place, O(1) space | P09, P31 |
| modulo 10^9+7 | P13 |
| pairs with sum / difference | P18, P08, P16 |
| minimise the maximum / maximise the minimum | P27 |
| next greater / smaller / nearest | P35 |
| prerequisites / order of tasks | P48 |
| connect everything with minimum cost | P49 |
| intervals / overlap / meetings | P23 |
| palindrome | P11, P31, P28 |
| binary tree | P37, P38 |
| BST | P39 |
| linked list | P30, P31, P32 |
| brackets / expression | P34 |
| many queries l..r | P02 |
| add x to a range many times | P03 |
| sum over ALL subarrays | P04 |
| XOR / bits / binary | P14, P15, P16 |
| distinct / frequency / anagram | P17 |
| grid regions / islands | P45, P46 |
| pick items within a capacity | P44 |
| top-left to bottom-right | P43 |
| LRU / evict | P33 |

### 0: Start it
#### The same idea, different start: quick table

| You need | Start with | Why |
|---|---|---|
| running max / min | A[0] (or -inf / +inf) | the first element is a real candidate |
| count / sum | 0 | identity for addition |
| product | 1 | identity for multiplication (0 would kill it) |
| xor | 0 | identity for xor |
| and | -1 (all ones) | identity for and |
| prefix array | n+1 cells, pre[0] = 0 | the empty prefix |
| prefix map, LONGEST subarray | {0: -1} | the empty prefix ends before index 0 |
| prefix map, COUNT of subarrays | {0: 1} | one empty prefix already exists |
| frequency map | {} and .get(x, 0) | no KeyError |
| Kadane | cur = best = A[0] | all-negative arrays |
| two pointers | l = 0, r = n-1, after sorting |  |
| fixed window | sum of the first k elements |  |
| binary search on index | lo = 0, hi = n-1 | hi = n for insert position |
| binary search on answer | smallest and largest possible ANSWER | not array indexes |
| BFS visited | mark when you PUSH | avoids duplicates in the queue |
| DFS visited | mark BEFORE recursing | avoids infinite loops |
| distance array | INF everywhere, 0 at the source |  |
| DP, minimum | INF except the base cells |  |
| DP, count ways | dp[0] = 1 | one way to make nothing |
| DP, maximum value | all 0 |  |
| stack for next greater | [] holding INDEXES | check not empty before pop / peek |
| result array | -1 by default | 'no answer' marker |
| linked list | dummy node in front; prev = None | head may change |
| heap | []; push -x for a max-heap | heapq is a min-heap |
| backtracking | path = [], out = []; save path[:] | copy, or later undo erases it |
| modulo | mod = 10**9+7; (a % m + m) % m | negative numbers |
| tree recursion | base case for None |  |
| union-find | parent[i] = i |  |
| topological sort | indegree array; queue every indegree-0 node |  |

### 0: Twist it
#### The 8 kinds of twist

| Twist | What changes |
|---|---|
| Change what you store | a number -> a node -> (row, col, time) or (value, list id). BFS and heap problems often differ only here. |
| Change the question | exists -> count -> longest / shortest -> list all. Same loop, different bookkeeping. |
| Add a constraint | positives only -> negatives allowed (window breaks, use prefix + map); at most K; no two adjacent; at most one change. |
| Add a dimension | 1D -> 2D (array -> matrix, line -> grid); one source -> many sources; one array -> two arrays. |
| Flip the objective | minimise the maximum <-> maximise the minimum; first occurrence <-> last occurrence; smaller <-> greater. |
| Change the setting | offline -> stream (online); unweighted -> weighted; sorted -> rotated; line -> circle. |
| Add a speed requirement | O(n^2) -> O(n log n) -> O(n): the same problem solved with a better pattern (pair sum: nested loops -> sort + two pointers -> hash map). |
| Combine two patterns | the usual way a hard problem is built. See the combination list in this file. |

#### Combinations (how hard problems are built)

| Combination | Patterns | Seen in your pool |
|---|---|---|
| Prefix sum + hash map | P02 + P17 | Subarray Sum Equals K, Longest Subarray Zero Sum |
| Sort + two pointers | P22 + P08 | 3 Sum, closest pair |
| Stack + row-by-row histogram | P35 + P10 | Max Rectangle in Binary Matrix |
| BFS + heap = Dijkstra | P46 + P41 | Dijkstra |
| Binary search + greedy check | P27 + P23 | Allocate Books, Painter's Partition |
| Hash map + doubly linked list | P17 + P30 | LRU Cache, Copy List |
| Two heaps | P41 + P41 | Running Median |
| Sort + heap | P23 + P41 | Meeting Rooms II, Finish Maximum Jobs |
| DFS + undo | P45 + P29 | Print All Maze Paths, Shortest Path in a Binary Maze with Hurdles |
| Tree + BFS + column dictionary | P38 + P17 | Vertical Order, Top View |
| Middle + reverse + compare | P31 + P30 | Palindrome List, Reorder List |
| Merge sort + counting | P21 | Inversion Count |
| Histogram of heights per row | P35 | Max Rectangle in Binary Matrix |
| DP + modular arithmetic | P42 + P13 | Ways to Decode, N digit numbers (answers mod 10^9+7) |

### 0: Overview
**49 patterns in 11 families cover all 357 problem files (341 unique titles).**

| Family | Patterns | Problems |
|---|---|---|
| Arrays, subarrays, matrices, strings | P01-P11 (11) | 88 |
| Math and bits | P12-P16 (5) | 42 |
| Hashing | P17-P20 (4) | 23 |
| Sorting | P21-P25 (5) | 23 |
| Binary search | P26-P27 (2) | 18 |
| Recursion and backtracking | P28-P29 (2) | 24 |
| Linked list, stack, queue | P30-P36 (7) | 44 |
| Trees | P37-P40 (4) | 35 |
| Heaps | P41-P41 (1) | 13 |
| Dynamic programming | P42-P44 (3) | 27 |
| Graphs | P45-P49 (5) | 20 |

Biggest patterns by problem count: P02 (17), P28 (16), P10 (14), P30 (14), P37 (14), P13 (13), P44 (13), P41 (13).

## Chapter 1. Arrays, strings, math and bits  (⭐ 2 of 16)

### P01 · One pass with running state  (10 problems)

**Spot it:** find largest / second largest / first / last / count; one scan is enough; best profit from one buy-sell

**Start it:** max -> A[0] (or -inf); min -> A[0] (or +inf); count -> 0; positions -> -1

**Write it:**
```python
best = A[0]
for x in A:
    best = max(best, x)
```
Pool problems, smallest solution first: Max Min of an Array (1.2); Array Rotation (1.2, 3.2) x2; Time to equality (1.2); Arithmetic Progression (2.1); Best Time to Buy and Sell Stocks I (1.3); Count of elements (1.2); Linear Search - Multiple Occurences (1.2); Second Largest (1.2); Closest MinMax (1.3)

**Twist it:**  
Ladder: max -> second max (two variables) -> best profit (running min, ans=max(ans,x-mn)) -> closest min/max positions  
In your pool (by solution size): Max Min of an Array (1.2) | Best Time to Buy and Sell Stocks I (1.3) | Closest MinMax (1.3)

### P02 · Prefix / suffix sums  (17 problems)

**Spot it:** many range queries; 'left part equals right part'; 'remove one index and ...'; 'everything except me'

**Start it:** pre[0] = 0 (the empty prefix) so the array has n+1 cells; even/odd prefixes -> two arrays; suffix is built right to left

**Write it:**
```python
pre = [0]*(n+1)
for i in range(n): pre[i+1] = pre[i] + A[i]
# sum(l..r) = pre[r+1] - pre[l]
```
Pool problems, smallest solution first: Subarray in given range (1.3); In-place Prefix Sum (1.3); Leaders in an array (1.3); Equilibrium index of an array (1.3, 3.2) x2; Special Subsequences AG - 2 (1.3); Product array puzzle (3.2); Pick from both sides! (1.3, 3.2) x2; Range Sum Query (1.3, 3.2) x2; Special Index (1.3, 3.2) x2; Sum of Odd indexed elements in a range (1.3); Even numbers in a range (1.3); Sum of Even indexed elements in a range (1.3); Rain Water Trapped (3.3)

**Twist it:**  
Ladder: range sum -> even/odd index sums -> equilibrium / special index -> product except self (prefix x suffix) -> rain water (prefix max, suffix max)  
In your pool (by solution size): Subarray in given range (1.3) | Pick from both sides! (1.3, 3.2) x2 | Rain Water Trapped (3.3)

### P03 · Difference array (range updates)  (1 problems)

**Spot it:** 'add x to every element from l to r', many times, then print the array

**Start it:** size n+1 so that r+1 is always valid; apply all updates first, ONE prefix pass at the end

**Write it:**
```python
d = [0]*(n+1)
for l, r, v in updates:
    d[l] += v; d[r+1] -= v
for i in range(1, n): d[i] += d[i-1]
```
Pool problems, smallest solution first: Continuous Sum Query (3.3)

**Twist it:**  
Ladder: one update -> many updates -> bookings / overlaps -> 2D difference  
In your pool (by solution size): Continuous Sum Query (3.3)

### P04 · Contribution counting  (6 problems)

**Spot it:** 'sum over ALL subarrays / submatrices / triplets'; brute force would be O(n^2) or O(n^3)

**Start it:** total = 0 (apply % mod if the answer is huge)

**Write it:**
```python
for i, x in enumerate(A):
    total += x * (i+1) * (n-i)   # x sits in (i+1)*(n-i) subarrays
```
Pool problems, smallest solution first: Sum of All Subarrays (1.4, 3.2) x2; Generate all subarrays (1.3); Sum of all Submatrices (3.3); Amazing Subarrays (2.4); Count Increasing Triplets (2.3)

**Twist it:**  
Ladder: enumerate subarrays -> sum of all subarrays -> vowels in all substrings -> submatrices (4 factors) -> triplets (left smaller x right larger)  
In your pool (by solution size): Sum of All Subarrays (1.4, 3.2) x2 | Sum of all Submatrices (3.3) | Count Increasing Triplets (2.3)

### P05 · Kadane (best sum ending here)  (3 problems)

**Spot it:** 'maximum sum contiguous subarray'; turn the problem into +1/-1 values first (flip)

**Start it:** start from A[0], NOT 0 (otherwise all-negative arrays give a wrong answer)

**Write it:**
```python
best = cur = A[0]
for x in A[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)
```
Pool problems, smallest solution first: Max Sum Contiguous Subarray (3.3); Maximum Subarray Easy (1.4); Flip (3.3)

**Twist it:**  
Ladder: max sum -> max sum with indices -> flip (+1/-1 then Kadane) -> max product (track min AND max) -> circular  
In your pool (by solution size): Max Sum Contiguous Subarray (3.3) | Maximum Subarray Easy (1.4) | Flip (3.3)

### P06 · Fixed-size window  (5 problems)

**Spot it:** 'subarray of length k', 'exactly K elements', 'every window of size k'

**Start it:** sum of the first k elements; best = that value; for distinct counts keep a count map and add/remove

**Write it:**
```python
s = sum(A[:k]); best = s
for i in range(k, n):
    s += A[i] - A[i-k]     # add the new, drop the old
    best = max(best, s)
```
Pool problems, smallest solution first: Maximum subarray sum of fixed length (1.4); Subarray with given sum and length (1.4, 3.2) x2; Subarray with least average (3.2); Distinct Numbers in Window (3.7)

**Twist it:**  
Ladder: max sum of size k -> given sum and length -> least average -> distinct numbers per window (map) -> window max (deque)  
In your pool (by solution size): Maximum subarray sum of fixed length (1.4) | Subarray with least average (3.2) | Distinct Numbers in Window (3.7)

### ⭐ P07 · Variable window / same-direction two pointers  (5 problems)

**Spot it:** 'longest / shortest subarray or substring such that ...'; works when all values are positive or a counter can be undone

**Start it:** l = 0; running state = 0; best = 0 for 'longest', inf for 'shortest'

**Write it:**
```python
l = 0; s = 0
for r in range(n):
    s += A[r]
    while s > target and l <= r:    # shrink until valid again
        s -= A[l]; l += 1
    # record the window A[l..r] here
```
Pool problems, smallest solution first: Subarray with given sum (3.7, 5.3) x2; Max Continuous Series of 1s (5.3); Length of longest consecutive ones (2.5); Minimum Window Substring (6.2)

**Twist it:**  
Ladder: sum equals target (positives) -> longest run of ones -> at most K flips -> minimum window substring (need counts)  
In your pool (by solution size): Subarray with given sum (3.7, 5.3) x2 | Length of longest consecutive ones (2.5) | Minimum Window Substring (6.2)

### P08 · Two pointers on sorted data  (10 problems)

**Spot it:** 'pair with given sum / difference', sorted input, 'triplet', 'container', 'closest pair'

**Start it:** l = 0, r = n-1 AFTER sorting; for three sorted arrays keep one pointer in each

**Write it:**
```python
A.sort(); l, r = 0, n-1
while l < r:
    t = A[l] + A[r]
    if t == X: ...; l += 1; r -= 1
    elif t < X: l += 1
    else: r -= 1
```
Pool problems, smallest solution first: Check Pair Sum (3.7, 5.2) x2; Container With Most Water (5.3); Good Pair (1.2); Pairs with Given Difference (5.3); Another Count Rectangles (5.2); 3 Sum (5.2); Array 3 Pointers (5.3); Closest pair from sorted arrays (5.2); Pairs with given sum II (5.2)

**Twist it:**  
Ladder: pair sum -> pair difference -> 3 sum (loop + pair) -> closest pair from two sorted arrays -> count rectangles  
In your pool (by solution size): Check Pair Sum (3.7, 5.2) x2 | Another Count Rectangles (5.2) | Pairs with given sum II (5.2)

### P09 · In-place swaps, partition, index as hash  (8 problems)

**Spot it:** 'in place', 'O(1) extra space', 'rearrange', '0s and 1s', 'first missing positive', 'next permutation'

**Start it:** i = 0 marks the border of the 'good' zone; for first-missing: place value x at index x-1

**Write it:**
```python
i = 0
for j in range(n):
    if A[j] is good:
        A[i], A[j] = A[j], A[i]; i += 1
```
Pool problems, smallest solution first: Wave Array (3.9); Elements Removal (2.1); Noble Integer (2.1); Sort 01 (3.9); Add One To Number (3.3); First Missing Integer (3.3); Minimum Swaps (3.3); Next Permutation (3.3)

**Twist it:**  
Ladder: move zeros / sort 0-1 -> wave array -> next permutation (pivot, swap, reverse) -> first missing integer (cyclic placement) -> minimum swaps  
In your pool (by solution size): Wave Array (3.9) | Add One To Number (3.3) | Next Permutation (3.3)

### P10 · Matrix walks  (14 problems)

**Spot it:** 'matrix / grid / rows and columns', 'diagonal', 'spiral', 'rotate', 'transpose', 'sorted row-wise and column-wise'

**Start it:** staircase starts at the top-right corner; spiral needs 4 borders (top, bottom, left, right); diagonal: i==j, anti-diagonal: i+j==const

**Write it:**
```python
# staircase search in a row- and column-sorted matrix
r, c = 0, m-1
while r < n and c >= 0:
    if A[r][c] == x: ...
    elif A[r][c] > x: c -= 1
    else: r += 1
```
Pool problems, smallest solution first: Main Diagonal Sum (2.3); Minor Diagonal Sum (2.3); Column Sum (2.3); Row Sum (2.3); Add the matrices (2.5); Matrix Scalar Product (2.3); Matrix Transpose (2.5); Anti Diagonals (2.3); Rotate Matrix (2.5); Boundary in Clockwise Direction (3.3); Row to Column Zero (2.3); Row with maximum number of ones (3.3); Search in a row wise and column wise sorted matrix (3.3); Spiral Order Matrix II (3.3)

**Twist it:**  
Ladder: row/column sums -> diagonals -> transpose + rotate -> spiral / boundary -> staircase search -> row with most ones  
In your pool (by solution size): Main Diagonal Sum (2.3) | Anti Diagonals (2.3) | Spiral Order Matrix II (3.3)

### P11 · String scan and expand around centre  (9 problems)

**Spot it:** 'palindromic substring', 'longest common prefix', 'case', 'reverse', 'anagram'

**Start it:** best = 0; centres are every index (odd length) and every gap (even length)

**Write it:**
```python
for c in range(n):
    for l, r in ((c, c), (c, c+1)):
        while l >= 0 and r < n and s[l] == s[r]:
            l -= 1; r += 1
        best = max(best, r - l - 1)
```
Pool problems, smallest solution first: Simple Reverse (2.5); Reverse the String (2.5); Count Occurrences (2.4); Isalnum() (2.4); Longest Common Prefix (2.4); Toggle Case (2.4); Check anagrams (2.5); String operations (2.4); Longest Palindromic Substring (2.4)

**Twist it:**  
Ladder: reverse / toggle case -> common prefix (column by column) -> anagram check (counts) -> longest palindromic substring  
In your pool (by solution size): Simple Reverse (2.5) | Longest Common Prefix (2.4) | Longest Palindromic Substring (2.4)

### ⭐ P12 · Divisors and primes  (9 problems)

**Spot it:** 'factors / divisors', 'prime', 'perfect number', 'all primes up to n', 'coprime'

**Start it:** cnt = 0; sieve: is_p = [True]*(n+1), then set 0 and 1 to False and mark multiples from p*p

**Write it:**
```python
i = 1; cnt = 0
while i*i <= n:
    if n % i == 0:
        cnt += 1 if i*i == n else 2   # i and n//i
    i += 1
```
Pool problems, smallest solution first: Count of divisors (5.2); Count Factors - 2 (1.1, 3.1) x2; Divisor game (3.6); Lucky Numbers (5.2); Perfect Numbers (6.7) [Java]; Largest Coprime Divisor (3.6); Prime Sum (5.1); Find All Primes (5.1)

**Twist it:**  
Ladder: count factors (up to sqrt n) -> is prime -> all primes (sieve) -> largest coprime divisor (strip common factors) -> divisor game  
In your pool (by solution size): Count of divisors (5.2) | Perfect Numbers (6.7) [Java] | Find All Primes (5.1)

### P13 · GCD, modular arithmetic, power  (13 problems)

**Spot it:** 'modulo 10^9+7', 'very large', 'gcd / lcm', 'power', 'nCr', 'column title', 'rank of a permutation'

**Start it:** r = 1 for products; mod = 10**9+7; fix negatives with (a % m + m) % m; nCr % p uses pow(x, p-2, p)

**Write it:**
```python
def gcd(a, b):
    while b: a, b = b, a % b
    return a
def power(x, n, m):
    r = 1
    while n:
        if n & 1: r = r * x % m
        x = x * x % m; n >>= 1
    return r
```
Pool problems, smallest solution first: A, B and Modulo (3.6); Excel Column Number (5.3); Greatest Common Divisor (3.6); Pascal Triangle (5.2); Compute nCr % m (5.1); Consecutive Numbers Sum (5.1); Excel Column Title (5.3); Fast Power (3.5); Implement Power Function (3.6); Number of Digit One (5.1); Mod Sum (3.6); Sorted Permutation Rank (5.3); Delete one (3.6)

**Twist it:**  
Ladder: gcd -> fast power -> modular sums -> nCr % m (inverse) -> delete one (prefix and suffix gcd) -> base conversion (excel column) -> permutation rank  
In your pool (by solution size): A, B and Modulo (3.6) | Excel Column Title (5.3) | Delete one (3.6)

### P14 · Bit basics  (9 problems)

**Spot it:** 'binary', 'set bits', 'i-th bit', 'power of two', 'unset the last x bits'

**Start it:** cnt = 0; shifts use 1 << i (the 1 is the mask)

**Write it:**
```python
x & (1 << i)       # check bit i
x |= (1 << i)      # set
x &= ~(1 << i)     # unset
x ^= (1 << i)      # toggle
while x: x &= x-1; cnt += 1   # count set bits
```
Pool problems, smallest solution first: Set Bit (3.4); Toggle i-th bit (3.4); Unset i-th bit (3.4); Unset x bits from right (3.4); Help From Sam (3.4); Number of 1 Bits (3.1, 3.4) x3; Find nth Magic Number (3.4)

**Twist it:**  
Ladder: count set bits -> set / unset / toggle bit -> unset x bits from right -> nth magic number (read n's bits as base-5 digits)  
In your pool (by solution size): Set Bit (3.4) | Unset x bits from right (3.4) | Find nth Magic Number (3.4)

### P15 · XOR cancellation  (6 problems)

**Spot it:** 'every element appears twice except one', 'find the odd one out', 'two unique numbers'

**Start it:** r = 0 (xor identity); for 'others appear 3 times' keep a count of ones per bit, mod 3

**Write it:**
```python
r = 0
for x in A: r ^= x      # equal pairs cancel (a^a = 0)
```
Pool problems, smallest solution first: Single Number (3.4); Finding Good Days (3.4); Min XOR value (3.4); Single Number II (3.4); Single Number III (3.4); Strange Equality (3.4)

**Twist it:**  
Ladder: single number -> others appear 3 times (bit counts mod 3) -> two singles (split by lowest set bit x & -x) -> min XOR (sort, check neighbours)  
In your pool (by solution size): Single Number (3.4) | Single Number II (3.4) | Strange Equality (3.4)

### P16 · Per-bit counting  (5 problems)

**Spot it:** 'sum over all pairs of XOR / AND / different bits', 'subarray OR', 'maximum AND pair'

**Start it:** total = 0; one pass per bit position; apply mod if needed

**Write it:**
```python
for b in range(32):
    ones = sum((x >> b) & 1 for x in A)
    total += ones * (n - ones) * (1 << b)
```
Pool problems, smallest solution first: Interesting Array (3.1); Different Bits Sum Pairwise (3.1); Maximum AND Pair (3.4); Subarrays with OR 1 (3.4); SUBARRAY OR (3.4)

**Twist it:**  
Ladder: different bits pairwise -> max AND pair (build answer bit by bit from the top) -> subarrays with OR 1 (total minus all-zero runs) -> subarray OR  
In your pool (by solution size): Interesting Array (3.1) | Maximum AND Pair (3.4) | SUBARRAY OR (3.4)

## Chapter 2. Hashing, sorting and binary search  (⭐ 2 of 11)

### ⭐ P17 · Frequency map and set  (10 problems)

**Spot it:** 'distinct', 'count of each', 'first repeating / non-repeating', 'common elements', 'anagrams', 'frequency queries'

**Start it:** empty dict / set; use .get(x, 0); for 'first non-repeating' do a second pass over the ORIGINAL order

**Write it:**
```python
freq = {}
for x in A: freq[x] = freq.get(x, 0) + 1
seen = set()
for x in A:
    if x in seen: ...
    seen.add(x)
```
Pool problems, smallest solution first: Count distinct elements (3.7); First Non Repeating Element (3.7); First Repeating element (3.7); Group Anagrams 1 (5.9); Shaggy and distances (6.2); Count unique elements (3.7); Frequency of element query (3.7); Common Elements (3.7); Sort Array in given Order (5.9); Nby3 Repeat Number (2.5)

**Twist it:**  
Ladder: count distinct -> frequency query -> first repeating / non-repeating -> common elements -> group anagrams (sorted word as key) -> majority n/3  
In your pool (by solution size): Count distinct elements (3.7) | Count unique elements (3.7) | Nby3 Repeat Number (2.5)

### P18 · Complement lookup (two-sum map)  (3 problems)

**Spot it:** 'pairs with sum / difference', 'divisible by M', 'count the pairs'

**Start it:** empty map; add x AFTER counting so an element never pairs with itself; for 'divisible by M' store remainders

**Write it:**
```python
seen = {}
for x in A:
    ans += seen.get(X - x, 0)      # partners seen EARLIER
    seen[x] = seen.get(x, 0) + 1
```
Pool problems, smallest solution first: Count Pair Sum (3.7); Count Pair Difference (3.7); Pair Sum divisible by M (3.6)

**Twist it:**  
Ladder: does a pair exist -> count pairs -> pair difference (x-k and x+k) -> divisible by M (remainder (m - x%m) % m)  
In your pool (by solution size): Count Pair Sum (3.7) | Count Pair Difference (3.7) | Pair Sum divisible by M (3.6)

### P19 · Prefix sum + hash map  (9 problems)

**Spot it:** 'subarray with sum K / zero sum', negatives allowed (so a window will not work), 'count / longest'

**Start it:** THE SEED MATTERS: {0: -1} when you want the longest (store only the first index); {0: 1} when you want the count; pre = 0

**Write it:**
```python
first = {0: -1}      # LONGEST: earliest index of each prefix
cnt   = {0: 1}       # COUNT: how many times each prefix occurred
pre = 0
for i, x in enumerate(A):
    pre += x
    # longest: if pre-K in first: best = max(best, i - first[pre-K]); first.setdefault(pre, i)
    # count:   ans += cnt.get(pre-K, 0); cnt[pre] = cnt.get(pre, 0) + 1
```
Pool problems, smallest solution first: Colorful Number (2.5, 5.9) x2; Longest Subarray Zero Sum (3.7, 5.9) x2; Count Subarray Zero Sum (3.7); Sub-array with 0 sum (3.7); Count Subarrays (5.9); Longest Consecutive Sequence (3.7); Subarray Sum Equals K (3.7)

**Twist it:**  
Ladder: zero-sum exists -> count zero-sum -> longest zero-sum -> sum equals K -> colourful number / consecutive sequence (set instead of map)  
In your pool (by solution size): Colorful Number (2.5, 5.9) x2 | Sub-array with 0 sum (3.7) | Subarray Sum Equals K (3.7)

### P20 · Custom hash structure  (1 problems)

**Spot it:** 'implement a hashmap / hash table / set'

**Start it:** fixed number of buckets, each bucket a list (chaining); decide what to do on resize

**Write it:**
```python
buckets = [[] for _ in range(size)]
def put(k, v):
    b = buckets[hash(k) % size]
    for pair in b:
        if pair[0] == k: pair[1] = v; return
    b.append([k, v])
```
Pool problems, smallest solution first: Custom Hashmap (Chaining) (5.9)

**Twist it:**  
Ladder: put/get -> delete -> resize at a load factor -> open addressing  
In your pool (by solution size): Custom Hashmap (Chaining) (5.9)

### P21 · Merge-based (merge sort, inversions)  (5 problems)

**Spot it:** 'merge two sorted arrays', 'sort in O(n log n)', 'count pairs i<j with A[i] > A[j]'

**Start it:** i = j = 0; inv = 0 (inversions); copy leftovers at the end

**Write it:**
```python
def merge(L, R):
    i = j = 0; out = []
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: out.append(L[i]); i += 1
        else: out.append(R[j]); j += 1; inv += len(L) - i
    return out + L[i:] + R[j:]
```
Pool problems, smallest solution first: Sort subarray with left and right index (3.8); Max Chunks To Make Sorted (3.8); Merge Two Sorted Arrays (3.8); Merge Sort (3.8); Inversion count in an array (3.8)

**Twist it:**  
Ladder: merge two sorted -> merge sort -> inversion count (add len(L)-i) -> max chunks to make sorted (compare with prefix max)  
In your pool (by solution size): Sort subarray with left and right index (3.8) | Merge Two Sorted Arrays (3.8) | Inversion count in an array (3.8)

### P22 · Sort with a custom key / comparator  (4 problems)

**Spot it:** 'arrange to form the largest', 'sort by number of factors / last digit / distance'

**Start it:** nothing to set up; decide the key first, then the tie-breaker

**Write it:**
```python
A.sort(key=lambda x: (x % 10, x))       # tuple = tie-breakers
# pairwise rule (largest number):
# sorted(strs, key=cmp_to_key(lambda a, b: (b+a > a+b) - (b+a < a+b)))
```
Pool problems, smallest solution first: Factors sort (3.9) [empty file]; Largest Number (3.9) [empty file]; Tens Digit Sorting (3.9); B Closest Points to Origin (3.9)

**Twist it:**  
Ladder: sort by one key -> with tie-breaker -> pairwise comparator (largest number) -> k closest points (key = distance)  
In your pool (by solution size): Factors sort (3.9) [empty file] | Tens Digit Sorting (3.9) | B Closest Points to Origin (3.9)

### ⭐ P23 · Sort, then greedy sweep  (9 problems)

**Spot it:** 'intervals', 'minimum rooms / jobs / coins', 'assign / pair up', 'maximum number of tasks'

**Start it:** cur = first item; do not forget to append the LAST one after the loop

**Write it:**
```python
A.sort()                                   # by start, end or deadline
out = []; cur = A[0]
for s, e in A[1:]:
    if s <= cur[1]: cur[1] = max(cur[1], e)    # overlap -> merge
    else: out.append(cur); cur = [s, e]
out.append(cur)
```
Pool problems, smallest solution first: Another Coin Problem (6.1); Assign Mice to Holes (6.1); Finish Maximum Jobs (6.1); Best Time to Buy and Sell Stocks II (6.8) [Java]; Meeting Rooms II (6.2); Distribute Candy (6.1); Merge Sorted Overlapping Intervals - 2 (3.3); Merge Intervals - 2 (3.3); Seats (6.1)

**Twist it:**  
Ladder: merge intervals -> rooms needed (sorted starts vs ends) -> jobs by end time -> mice to holes / seats (sort and pair) -> candy (two passes)  
In your pool (by solution size): Another Coin Problem (6.1) | Meeting Rooms II (6.2) | Seats (6.1)

### P24 · Quick partition and quickselect  (3 problems)

**Spot it:** 'quick sort', 'partition around a pivot', 'kth smallest without sorting everything'

**Start it:** pivot = last element; i = lo; the returned index is the pivot's FINAL place

**Write it:**
```python
def partition(A, lo, hi):
    p = A[hi]; i = lo
    for j in range(lo, hi):
        if A[j] < p: A[i], A[j] = A[j], A[i]; i += 1
    A[i], A[hi] = A[hi], A[i]
    return i
```
Pool problems, smallest solution first: Kth Smallest Element (2.1); Partition Index (3.9); Quick Sort (3.9)

**Twist it:**  
Ladder: partition -> quick sort (recurse both sides) -> quickselect (recurse one side only)  
In your pool (by solution size): Kth Smallest Element (2.1) | Partition Index (3.9) | Quick Sort (3.9)

### P25 · Counting sort  (2 problems)

**Spot it:** 'values in a small range', 'sort in O(n)'

**Start it:** array size = max value + 1 (only works when values are small); shift by min for negatives

**Write it:**
```python
cnt = [0] * (max(A) + 1)
for x in A: cnt[x] += 1
out = [v for v in range(len(cnt)) for _ in range(cnt[v])]
```
Pool problems, smallest solution first: Smallest Number (3.8); Count Sort (3.8)

**Twist it:**  
Ladder: plain counting sort -> with negatives (offset) -> stable version using prefix counts  
In your pool (by solution size): Smallest Number (3.8) | Count Sort (3.8)

### P26 · Binary search on a sorted array  (8 problems)

**Spot it:** 'sorted', 'O(log n)', 'first / last occurrence', 'rotated', 'peak', 'insert position', 'square root'

**Start it:** lo = 0, hi = n-1 (use hi = n for 'insert position'); decide what to do on a match

**Write it:**
```python
lo, hi = 0, n - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if A[mid] == x: ans = mid; hi = mid - 1     # keep going left for FIRST occurrence
    elif A[mid] < x: lo = mid + 1
    else: hi = mid - 1
```
Pool problems, smallest solution first: Find a peak element (4.1); Single Element in Sorted Array (4.1); Sorted Insert Position (4.1); Square Root of Integer (4.1); Matrix Search (4.1); Rotated Sorted Array Search (4.1); Median of two sorted arrays (4.1); Search for a Range (4.1)

**Twist it:**  
Ladder: find x -> first and last position -> insert position / sqrt -> rotated sorted search -> peak element -> median of two sorted arrays  
In your pool (by solution size): Find a peak element (4.1) | Matrix Search (4.1) | Search for a Range (4.1)

### P27 · Binary search on the answer  (10 problems)

**Spot it:** 'minimise the maximum', 'maximise the minimum', 'at most K students / painters / parts', the answer is a number you can test

**Start it:** lo / hi are the smallest and largest possible ANSWERS (not array indexes); write feasible(mid) first

**Write it:**
```python
lo, hi = smallest_possible, largest_possible
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(mid): hi = mid        # minimising: try smaller
    else: lo = mid + 1
return lo
```
Pool problems, smallest solution first: Maximum height of staircase (4.1); Ath Magical Number (4.1); ADD OR NOT (4.1); Matrix Median (4.1); Minimum Difference (4.1); Aggressive cows (4.1); Painter's Partition Problem (4.1); Allocate Books (4.1); Special Integer (4.1); Find Smallest Again (4.1)

**Twist it:**  
Ladder: allocate books (min of max) -> painters -> aggressive cows (max of min: flip the comparison) -> Ath magical number (count <= mid with lcm) -> matrix median  
In your pool (by solution size): Maximum height of staircase (4.1) | Aggressive cows (4.1) | Find Smallest Again (4.1)

## Chapter 3. Recursion, lists, stacks, queues and trees  (⭐ 2 of 13)

### P28 · Recursion basics  (16 problems)

**Spot it:** 'using recursion', 'print 1 to N', 'sum of digits', 'kth symbol', 'tower of Hanoi'

**Start it:** write the base case first; decide what the function RETURNS

**Write it:**
```python
def f(n):
    if n == 0: return base           # stop
    return combine(n, f(n - 1))      # trust the smaller call
```
Pool problems, smallest solution first: Find Factorial! (3.5); Sum of Digits! (3.5); Max of an Array Using Recursion (3.5); Print 1 to A function (3.5); Print A to 1 function (3.5); Print Array using Recursion (3.5); Check Palindrome using Recursion (3.5); Decreasing Increasing in one Function (3.5); First Index using Recursion (3.5); Kth Symbol - Hard (5.4); Find Fibonacci - II (3.5); Is magic (3.5); Kth Symbol - Easy (5.4); Tower of Hanoi (3.5); All Indices Of Array (3.5); Last Index using Recursion (3.5)

**Twist it:**  
Ladder: factorial / print -> fibonacci (two calls) -> palindrome / first index / all indices -> Tower of Hanoi -> kth symbol (use the parent's value)  
In your pool (by solution size): Find Factorial! (3.5) | First Index using Recursion (3.5) | Last Index using Recursion (3.5)

### P29 · Backtracking (choose, recurse, undo)  (8 problems)

**Spot it:** 'all subsets / permutations / combinations', 'print all paths', 'generate all valid'

**Start it:** path = [], out = []; save path[:] not path; mark visited before, unmark after

**Write it:**
```python
def go(i, path):
    if i == n: out.append(path[:]); return      # COPY the path
    path.append(A[i]); go(i + 1, path)           # choose
    path.pop();        go(i + 1, path)           # undo / skip
```
Pool problems, smallest solution first: Generate Subsets (5.4); Letter Phone (5.4); Permutations (5.4); Subset Sum equal to K (5.4); Generate all Parentheses II (5.4); Print All Maze Paths (5.4); Print paths in Staircase (5.4); Shortest path in a Binary Maze with Hurdles (5.4)

**Twist it:**  
Ladder: subsets -> permutations (used[] array) -> parentheses (open/close counts) -> subset sum K (prune) -> maze paths (visited mark / unmark)  
In your pool (by solution size): Generate Subsets (5.4) | Generate all Parentheses II (5.4) | Shortest path in a Binary Maze with Hurdles (5.4)

### P30 · Linked list pointer rewiring  (14 problems)

**Spot it:** 'reverse', 'insert / delete', 'swap in pairs', 'reorder', 'partition around x', 'copy with random pointer'

**Start it:** prev = None; use a dummy node in front when the head can change; save cur.next BEFORE you rewire

**Write it:**
```python
prev = None; cur = head
while cur:
    nxt = cur.next
    cur.next = prev            # flip
    prev, cur = cur, nxt
return prev
```
Pool problems, smallest solution first: Reverse in a range (1.2); Print Linked List (4.2); Remove Duplicates from Sorted List (4.2); Reverse Linked List (4.2); kth Node in a List (4.2); Delete in Linked List (4.2); Swap List Nodes in pairs (4.2); K reverse linked list (4.2); Copy List (4.2); Add Two Numbers as Lists (4.2); Partition List (4.2); Reverse Link List II (4.2); Insert in Linked List (4.2); Reorder List (4.2)

**Twist it:**  
Ladder: print / kth node -> insert / delete -> reverse -> reverse between m and n -> reverse in groups of K -> reorder list (middle + reverse + interleave)  
In your pool (by solution size): Reverse in a range (1.2) | K reverse linked list (4.2) | Reorder List (4.2)

### P31 · Fast and slow pointers  (6 problems)

**Spot it:** 'middle', 'cycle / loop', 'palindrome list', 'nth from the end', 'intersection'

**Start it:** both start at head; for 'nth from the end' move fast n steps first (gap), then move both

**Write it:**
```python
slow = fast = head
while fast and fast.next:
    slow = slow.next; fast = fast.next.next
# slow is now the middle
```
Pool problems, smallest solution first: Middle element of linked list (4.2); Intersection of Linked Lists (4.2); Remove Nth Node from List End (4.2); Longest Palindromic List (4.2); Palindrome List (4.2); Remove Loop from Linked List (4.2)

**Twist it:**  
Ladder: middle -> nth from end (gap) -> palindrome list -> cycle detect -> remove loop (find start) -> intersection (switch heads)  
In your pool (by solution size): Middle element of linked list (4.2) | Longest Palindromic List (4.2) | Remove Loop from Linked List (4.2)

### P32 · Merge and sort lists  (3 problems)

**Spot it:** 'merge sorted lists', 'sort a linked list', 'flatten', 'merge K lists'

**Start it:** dummy node avoids special-casing the head; attach the leftover list at the end

**Write it:**
```python
dummy = tail = ListNode(0)
while a and b:
    if a.val <= b.val: tail.next, a = a, a.next
    else: tail.next, b = b, b.next
    tail = tail.next
tail.next = a or b
```
Pool problems, smallest solution first: Merge Two Sorted Lists (4.2); Flatten a linked list (4.2); Sort List (4.2)

**Twist it:**  
Ladder: merge two -> sort list (split at middle, merge) -> flatten multilevel -> merge K lists (heap)  
In your pool (by solution size): Merge Two Sorted Lists (4.2) | Flatten a linked list (4.2) | Sort List (4.2)

### P33 · Hashmap + doubly linked list (LRU)  (1 problems)

**Spot it:** 'LRU cache', 'evict the least recently used', O(1) get and put

**Start it:** dummy head and tail linked to each other; capacity; every get also refreshes recency

**Write it:**
```python
d = {}                       # key -> node
# head <-> n1 <-> n2 <-> tail   (front = most recent)
# get: move node to front.  put: add at front;
# if over capacity: remove node before tail and del d[key]
```
Pool problems, smallest solution first: LRU Cache (4.2)

**Twist it:**  
Ladder: get/put with capacity -> update existing key -> LFU (frequency lists)  
In your pool (by solution size): LRU Cache (4.2)

### P34 · Stack: matching and evaluating  (10 problems)

**Spot it:** 'brackets', 'evaluate expression', 'postfix / infix', 'remove adjacent duplicates', 'undo', 'min in O(1)'

**Start it:** empty stack; ALWAYS check 'st' is not empty before pop / peek; leftovers at the end mean invalid

**Write it:**
```python
st = []
for ch in s:
    if ch in "([{": st.append(ch)
    elif st and match(st[-1], ch): st.pop()
    else: return False
return not st
```
Pool problems, smallest solution first: Double Character Trouble (4.3); Sort stack using another stack (4.3); Passing game (4.3); Balanced Paranthesis (4.3); Redundant Braces (4.3); Evaluate Expression (4.3); Queue Using Stacks (4.4); Min Stack (4.3); Check two bracket expressions (4.3); Infix to Postfix (4.3)

**Twist it:**  
Ladder: balanced brackets -> redundant braces -> evaluate postfix -> infix to postfix (precedence) -> min stack (parallel stack) -> queue using stacks  
In your pool (by solution size): Double Character Trouble (4.3) | Evaluate Expression (4.3) | Infix to Postfix (4.3)

### ⭐ P35 · Monotonic stack  (6 problems)

**Spot it:** 'next greater / smaller', 'nearest', 'largest rectangle', 'span', 'sum of subarray max minus min'

**Start it:** st = [] holds INDEXES (so you can get widths); res default -1; flip the comparison for 'smaller'; scan right-to-left for 'previous'

**Write it:**
```python
st = []; res = [-1] * n
for i, x in enumerate(A):
    while st and A[st[-1]] < x:      # x is the next greater of those
        res[st.pop()] = x
    st.append(i)
```
Pool problems, smallest solution first: Next Greater (4.3); Nearest Smaller Element (4.3); Largest Rectangle in Histogram (4.3); Max Rectangle in Binary Matrix (4.3, 6.4) x2; MAX and MIN (4.3)

**Twist it:**  
Ladder: next greater -> nearest smaller -> histogram (width between previous and next smaller) -> max rectangle in binary matrix (histogram per row) -> sum of max-min  
In your pool (by solution size): Next Greater (4.3) | Largest Rectangle in Histogram (4.3) | MAX and MIN (4.3)

### P36 · Queue and deque  (4 problems)

**Spot it:** 'first N numbers made of ...', 'first non-repeating in a stream', 'sliding window maximum', 'queue simulation'

**Start it:** queue seeded with the starting item(s); monotonic deque stores indexes and pops from the back while smaller

**Write it:**
```python
q = deque([1])
while q:
    x = q.popleft()
    for nxt in (x*10+1, x*10+2, x*10+3):
        q.append(nxt)            # generates numbers in sorted order
```
Pool problems, smallest solution first: N integers containing only 1, 2 & 3 (4.4); Unique Letter (4.4); Parking Ice Cream Truck (4.4); Sum of min and max (4.4)

**Twist it:**  
Ladder: generate numbers in order -> first unique in a stream (queue + counts) -> window maximum (deque) -> sum of min and max over windows  
In your pool (by solution size): N integers containing only 1, 2 & 3 (4.4) | Parking Ice Cream Truck (4.4) | Sum of min and max (4.4)

### ⭐ P37 · Tree recursion  (14 problems)

**Spot it:** 'binary tree', 'height / depth', 'same tree', 'path sum', 'diameter', 'LCA', 'invert', 'traversal'

**Start it:** base case for None (0, None or True depending on the question); a global/nonlocal best for diameter-style answers

**Write it:**
```python
def f(node):
    if not node: return base
    L = f(node.left); R = f(node.right)
    return combine(L, R, node.val)
```
Pool problems, smallest solution first: Path Sum (5.6, 5.7) x2; Invert the Binary Tree (5.8); Identical Binary Trees (5.8); Inorder Traversal (5.5); Postorder Traversal (5.5); Preorder Traversal (5.5); Diameter of binary tree (5.8); Morris Inorder Traversal (5.7); Balanced Binary Tree (5.6); Sum binary tree or not (5.5); Equal Tree Partition (5.6); Least Common Ancestor (5.7); Largest Distance between nodes of a Tree (6.7) [Java]

**Twist it:**  
Ladder: inorder / preorder / postorder -> height -> balanced (height + flag) -> diameter (best = L+R) -> path sum -> LCA -> Morris (O(1) space)  
In your pool (by solution size): Path Sum (5.6, 5.7) x2 | Diameter of binary tree (5.8) | Largest Distance between nodes of a Tree (6.7) [Java]

### P38 · Level order (tree BFS)  (5 problems)

**Spot it:** 'level by level', 'right / left view', 'top view', 'vertical order', 'next pointer'

**Start it:** queue holds the root (check root is not None); fix the level size with len(q) BEFORE the inner loop

**Write it:**
```python
q = deque([root])
while q:
    for _ in range(len(q)):          # one level at a time
        node = q.popleft()
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)
```
Pool problems, smallest solution first: Next Pointer Binary Tree (5.8); Top View of Binary tree (5.8); Right View of Binary tree (5.5); Level Order (5.5); Vertical Order traversal (5.8)

**Twist it:**  
Ladder: level order -> right view (last node per level) -> next pointers -> top view / vertical order (carry a column index with each node)  
In your pool (by solution size): Next Pointer Binary Tree (5.8) | Right View of Binary tree (5.5) | Vertical Order traversal (5.8)

### P39 · BST property  (12 problems)

**Spot it:** 'BST', 'sorted inorder', 'kth smallest', 'in a range', 'two sum in BST', 'LCA in BST'

**Start it:** lo = -inf, hi = +inf; inorder of a BST is sorted; search / insert: go left if x < node.val else right

**Write it:**
```python
def valid(node, lo=float('-inf'), hi=float('inf')):
    if not node: return True
    return (lo < node.val < hi and valid(node.left, lo, node.val)
            and valid(node.right, node.val, hi))
```
Pool problems, smallest solution first: Check for BST with One Child (5.6); LCA in BST (5.7); Kth Smallest Element In BST (5.7); Sorted Array To Balanced BST (5.6); Valid Binary Search Tree (5.6); Search in BST (5.6); Two Sum BST (5.6); BST nodes in a range (5.6); Delete a node in BST (5.6); Distance between Nodes of BST (5.7); Recover Binary Search Tree (5.7); Common Nodes in Two BST (5.7)

**Twist it:**  
Ladder: search -> valid BST -> kth smallest (inorder count) -> LCA in BST -> delete a node (3 cases) -> two sum BST (two iterators) -> recover BST  
In your pool (by solution size): Check for BST with One Child (5.6) | Two Sum BST (5.6) | Common Nodes in Two BST (5.7)

### P40 · Build and serialize trees  (4 problems)

**Spot it:** 'construct from inorder and preorder / postorder', 'serialize / deserialize'

**Start it:** index map {value: inorder position}; a moving pointer into preorder (postorder: from the end, build RIGHT first)

**Write it:**
```python
# preorder[0] is the root; its position in inorder splits left / right
pos = {v: i for i, v in enumerate(ino)}
def build(lo, hi):
    if lo > hi: return None
    root = TreeNode(pre[next_i]); ...
```
Pool problems, smallest solution first: Serialize Binary Tree (5.5); Binary Tree From Inorder And Postorder (5.6); Binary Tree From Inorder And Preorder (5.6); Deserialize Binary Tree (5.5)

**Twist it:**  
Ladder: preorder + inorder -> postorder + inorder -> serialize with null markers -> deserialize  
In your pool (by solution size): Serialize Binary Tree (5.5) | Binary Tree From Inorder And Preorder (5.6) | Deserialize Binary Tree (5.5)

## Chapter 4. Heaps and Dynamic Programming  (⭐ 4 of 4)

### ⭐ P41 · Heap (top-K, merge, two heaps)  (13 problems)

**Spot it:** 'kth largest / smallest', 'top K', 'merge K sorted', 'running median', 'repeatedly take the smallest'

**Start it:** empty heap; Python's heapq is a MIN-heap (push -x for a max-heap); push tuples like (value, id)

**Write it:**
```python
import heapq
h = []
for x in A:
    heapq.heappush(h, x)
    if len(h) > k: heapq.heappop(h)     # h[0] is the kth largest
```
Pool problems, smallest solution first: Build a Heap (6.1); Maximum array sum after B negations (6.1); Flipkart's Challenge in Effective Inventory Management (6.1); Connect ropes (6.1); Heap Queries (6.1); K Places Apart (6.2); Minimum largest element (6.1); Ath largest element (6.1); Misha and Candies (6.1); Running Median (6.1); Product of 3 (6.1); Kth Smallest Element in a Sorted Matrix (6.1); Merge K Sorted Lists (6.1)

**Twist it:**  
Ladder: kth largest -> connect ropes (pop two, push sum) -> merge K lists -> kth in sorted matrix -> running median (max-heap low + min-heap high)  
In your pool (by solution size): Build a Heap (6.1) | Minimum largest element (6.1) | Merge K Sorted Lists (6.1)

### ⭐ P42 · DP on one index  (11 problems)

**Spot it:** 'number of ways', 'minimum cost / steps', 'cannot pick adjacent', 'decode', 'catalan-style counts'

**Start it:** base cells dp[0] / dp[1]; know which cell is the ANSWER; min problems start at inf, count problems dp[0] = 1

**Write it:**
```python
dp = [0] * (n + 1); dp[0] = base0; dp[1] = base1   # n >= 1
for i in range(2, n + 1):
    dp[i] = combine(dp[i-1], dp[i-2])
```
Pool problems, smallest solution first: Fibonacci Number (6.3); Intersecting Chords in a Circle (6.4); Stairs (6.3); Max Product Subarray (6.3); Minimum Number of Squares (6.3); Unique Binary Search Trees II (6.4); Max Sum Without Adjacent Elements (6.4); Jump Game 2 (6.8) [Java]; N digit numbers (6.4); Maximum Sum Value (6.3); Ways to Decode (6.7) [Java]

**Twist it:**  
Ladder: stairs / fibonacci -> no two adjacent (take or skip) -> min squares (min over j) -> decode ways (digit rules) -> catalan (dp[i] = sum dp[j] * dp[i-1-j])  
In your pool (by solution size): Fibonacci Number (6.3) | Unique Binary Search Trees II (6.4) | Ways to Decode (6.7) [Java]

### ⭐ P43 · DP on a grid  (3 problems)

**Spot it:** 'top-left to bottom-right moving right / down', 'unique paths', 'minimum path sum', 'triangle'

**Start it:** dp[0][0] = A[0][0]; cells outside the grid = INF (for min) or 0 (for counting paths); blocked cell = 0 ways

**Write it:**
```python
for i in range(n):
    for j in range(m):
        if i == 0 and j == 0: dp[0][0] = A[0][0]; continue
        up   = dp[i-1][j] if i else INF
        left = dp[i][j-1] if j else INF
        dp[i][j] = A[i][j] + min(up, left)
```
Pool problems, smallest solution first: Min Sum Path in Triangle (6.4); Min Sum Path in Matrix (6.4); Unique Paths in a Grid (6.4)

**Twist it:**  
Ladder: count paths -> min path sum -> obstacles (blocked = 0) -> triangle (work bottom-up)  
In your pool (by solution size): Min Sum Path in Triangle (6.4) | Min Sum Path in Matrix (6.4) | Unique Paths in a Grid (6.4)

### ⭐ P44 · DP: knapsack and choices  (13 problems)

**Spot it:** 'pick items within a capacity', 'coin change ways / minimum coins', 'cut a rod', 'subset with a given sum', 'distinct subsequences'

**Start it:** dp all 0 for max value; dp[0] = 1 and rest 0 for COUNTING ways; dp[0] = 0 and rest inf for MIN coins

**Write it:**
```python
dp = [0] * (W + 1)
for w, v in items:
    for c in range(W, w - 1, -1):         # 0/1: loop DOWN (each item once)
        dp[c] = max(dp[c], dp[c - w] + v)
# unbounded: loop c UP from w to W
```
Pool problems, smallest solution first: 0-1 Knapsack (6.5); Coin Sum Infinite (6.5); Cutting a Rod (6.5); Let's Party (6.5); Unbounded Knapsack (6.5); Buying Candies (6.5); Distinct Subsequences (6.5); Ways to send the signal (6.5); Length of Longest Fibonacci Subsequence (6.5); 0-1 Knapsack II (6.5); Tushar's Birthday Party (6.5); Fractional Knapsack (6.5); Flip Array (6.7) [Java]

**Twist it:**  
Ladder: 0/1 knapsack -> unbounded (flip the loop direction) -> coin ways (coins outer loop) -> cutting a rod -> two-string DP (distinct subsequences)  
In your pool (by solution size): 0-1 Knapsack (6.5) | Distinct Subsequences (6.5) | Flip Array (6.7) [Java]

## Chapter 5. Graphs  (⭐ 5 of 5)

### ⭐ P45 · Graph DFS and components  (8 problems)

**Spot it:** 'connected components', 'is there a path', 'cycle', 'islands', 'regions', 'flood fill'

**Start it:** adjacency list; seen set marked BEFORE recursing; directed cycle needs 3 states (new / on stack / done); grid: 4 neighbours + bounds check

**Write it:**
```python
from collections import defaultdict
adj = defaultdict(list)
for u, v in edges: adj[u].append(v); adj[v].append(u)
seen = set()
def dfs(u):
    seen.add(u)
    for v in adj[u]:
        if v not in seen: dfs(v)
```
Pool problems, smallest solution first: First Depth First Search (6.6) [Java]; Path in Directed Graph (6.6); Cycle in Directed Graph (6.6); Connected Components in an Undirected Graph (6.6); Number of islands (6.8) [Java]; Black Shapes (6.6) [Java]; Capture Regions on Board (6.6) [Java]; Maximum Depth (6.6) [Java]

**Twist it:**  
Ladder: components -> path exists -> cycle in a directed graph (colours) -> grid islands (flood fill) -> capture regions (DFS from the border)  
In your pool (by solution size): First Depth First Search (6.6) [Java] | Number of islands (6.8) [Java] | Maximum Depth (6.6) [Java]

### ⭐ P46 · BFS for shortest steps  (5 problems)

**Spot it:** 'minimum number of moves / steps / minutes', 'shortest path (unweighted)', 'spreads every minute'

**Start it:** queue seeded with the source (ALL sources at once for multi-source); mark seen when you PUSH, not when you pop

**Write it:**
```python
q = deque([(src, 0)]); seen = {src}
while q:
    u, d = q.popleft()
    if u == target: return d
    for v in neighbours(u):
        if v not in seen: seen.add(v); q.append((v, d + 1))
```
Pool problems, smallest solution first: Knight On Chess Board (6.6) [Java]; Shortest Distance in a Maze (6.8) [Java]; Another BFS (6.7) [Java]; Rotten Oranges (6.6) [Java]; Valid Path (6.8) [Java]

**Twist it:**  
Ladder: plain BFS -> grid with 4 directions -> knight moves (8 directions) -> maze with walls -> rotten oranges (all sources, answer = number of levels)  
In your pool (by solution size): Knight On Chess Board (6.6) [Java] | Another BFS (6.7) [Java] | Valid Path (6.8) [Java]

### ⭐ P47 · Dijkstra (weighted shortest path)  (1 problems)

**Spot it:** 'shortest path with weights / costs / time'

**Start it:** dist = INF everywhere except source = 0; heap holds (distance, node); weights must be non-negative

**Write it:**
```python
from heapq import heappush, heappop
dist = [INF] * n; dist[s] = 0; h = [(0, s)]
while h:
    d, u = heappop(h)
    if d > dist[u]: continue                  # stale entry
    for v, w in adj[u]:
        if d + w < dist[v]: dist[v] = d + w; heappush(h, (dist[v], v))
```
Pool problems, smallest solution first: Dijkstra (6.7) [Java]

**Twist it:**  
Ladder: single source -> path reconstruction (parent array) -> grid with costs -> many queries  
In your pool (by solution size): Dijkstra (6.7) [Java]

### ⭐ P48 · Topological sort  (2 problems)

**Spot it:** 'prerequisites', 'order of tasks', 'can all courses be finished', 'dependency'

**Start it:** indegree array; queue starts with ALL nodes of indegree 0

**Write it:**
```python
indeg = [0] * n; adj = [[] for _ in range(n)]
for u, v in edges: adj[u].append(v); indeg[v] += 1
q = deque(i for i in range(n) if indeg[i] == 0); order = []
while q:
    u = q.popleft(); order.append(u)
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
# len(order) < n  ->  cycle
```
Pool problems, smallest solution first: Possibility of Finishing (6.7) [Java]; Topological Sort (6.7) [Java]

**Twist it:**  
Ladder: give an order -> can everything finish (cycle check) -> lexicographically smallest order (heap instead of queue)  
In your pool (by solution size): Possibility of Finishing (6.7) [Java] | Topological Sort (6.7) [Java]

### ⭐ P49 · MST and union-find  (4 problems)

**Spot it:** 'connect everything with minimum cost', 'minimum spanning tree', 'is this edge in some MST', 'merging groups'

**Start it:** parent[i] = i; edges sorted by weight; cost = 0

**Write it:**
```python
parent = list(range(n))
cost = 0
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for w, u, v in sorted(edges):               # Kruskal
    ru, rv = find(u), find(v)
    if ru != rv: parent[ru] = rv; cost += w
```
Pool problems, smallest solution first: Damaged Roads (6.6) [Java]; Commutable Islands (6.6) [Java]; Construction Cost (6.6) [Java]; Edge in MST (6.6) [Java]

**Twist it:**  
Ladder: MST cost -> number of components -> is an edge in an MST (compare with the best alternative) -> construction cost / damaged roads variants  
In your pool (by solution size): Damaged Roads (6.6) [Java] | Construction Cost (6.6) [Java] | Edge in MST (6.6) [Java]
