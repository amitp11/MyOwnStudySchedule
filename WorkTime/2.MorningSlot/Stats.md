# Slot 1 Stats: folder 6

Reached: 2 Jan, A 30 of 30 done (9 clean, 9 partly, 12 missed), B 3 of 20 (all partly), C not started. Day incomplete, so the next session repeats the same day: folder 6 only, no new mix. The tables below are history and the weak list.

## Plan (2 Jan, latest; if Prompt.md and Stats.md clash, follow Stats.md)

- Today: folder 6 only. A21 to A30 easy multiple choice, then B (20 writes) and C (10 writes), 31 Dec style.
- Agreed after the retake: Mon 4 Jan is session 1, nothing new; first mix is session 2 (Tue 5 Jan).
- From Mon 4 Jan: sizes A 15, B 10, C 5; session 1 repeats today (folder 6 only). Redo missed writes from blank; 4-point check (start values, one item, index, return).
- After the repeat day is completed: mix in other folders (session table in Prompt.md): all folders mixed by session 5, topic-only talk from about 11 Jan. Next session number: 1.
- Levels: easy to start; gears per topic and per section (2 clean in a row up, 1 same, 0 down).
- If A, B and C are not all completed, nothing new comes in and the same day repeats next session.
- Have some results already: folders 1, 3, 4, 5. None yet: folder 2.

## History (short)

|Date|Set|Clean|Partly|Missed|
|---|---|---|---|---|
|2 Jan|A, 30 (20 fill-in, 10 choice)|9|9|12|
|2 Jan|B, 3|0|3|0|
|2 Jan|B retake, 15 (31 Dec writes)|3|12|0|
|31 Dec|A, 30|21|6|3|
|31 Dec|B, 20|4|12|4|
|31 Dec|C, 8|0|6|2|
|30 Dec|A, 30|22|1|7|

## Weak (teach or ask these early; add a one-line hook to new ones)

- 2 Jan retake, clean: Stocks II, coin change, coin ways
- 2 Jan retake, partly: 0-1 knapsack, unbounded knapsack, K largest, B negations, BFS, count groups, grid paths, min path sum, min squares, house rob
- Shown first, then rewritten (scored 1): number of islands, union-find
- Slips: box = room not item; range end (+1 only when you need box n); one-item case; BFS mixed with Dijkstra; pass the heap to heappop; push then trim; find(u), find(v)
- 2 Jan, A21-A30 missed: topological sort direction, unbounded vs 0/1 loop, union-find count, triangle path, running median, decode ways
- 2 Jan writes (1): stairs (index below 0), house rob (one house), min coins (dp[0], min, -1)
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

## Pattern scores (mark A, B, C after each question)

- ⭐ P07 · Variable window / same-direction two pointers
- ⭐ P12 · Divisors and primes
- ⭐ P17 · Frequency map and set
- ⭐ P23 · Sort, then greedy sweep
- ⭐ P35 · Monotonic stack
- ⭐ P37 · Tree recursion
- ⭐ P41 · Heap (top-K, merge, two heaps)
- ⭐ P42 · DP on one index
- ⭐ P43 · DP on a grid
- ⭐ P44 · DP: knapsack and choices
- ⭐ P45 · Graph DFS and components
- ⭐ P46 · BFS for shortest steps
- ⭐ P47 · Dijkstra (weighted shortest path)
- ⭐ P48 · Topological sort
- ⭐ P49 · MST and union-find