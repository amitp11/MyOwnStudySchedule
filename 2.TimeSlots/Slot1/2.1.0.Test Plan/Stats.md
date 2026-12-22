# Stats (last updated: 2026-12-22, after the "22 Dec" session)

Rules live in Code Plan.md. This file holds only what changes.

**Dates and labels**

- Exam: Fri 1 Jan 2027, folder 6 only. The all-folders exam has no date yet.
- No make-up sessions. Every session carries its real date. "22 Dec" is DONE. Next session: Wed 23 Dec.
- Study days left if every Mon-Sat is used: 23-26, 28-31 Dec (8 sessions). 1 Jan is exam day.
- Mix: 70% folder 6 [P], 30% folders 5, 4, 3, 2, 1 [J if within about 15 lines, else P].

**Current values**

- Bands: Java = easy only. Python = easy + easy-medium, about 60% easy-medium.
- Java window (counting started 19 Dec): 12 graded: 4 clean, 4 logic right with a slip, 4 wrong. Logic-right 67%. Needs 20 questions and over 90%. Not passing.
- Python window (needs 20 questions and over 90% logic accuracy): 37 graded across all sessions so far: 12 clean, 4 logic right with a slip, 17 wrong, 4 shown. Clean rate 32%, logic-right 43%. 21 Dec alone: 9 asked, 2 clean, 0 right with slip, 6 wrong, 1 shown. Not passing.
- Java share on 21 Dec: 6 of 15 = 40% (new target about 30% from 22 Dec).
- Study time 22 Dec: 2 h. 22 Dec answers were guided or hooked, so the windows above are unchanged.

**Session log (last 3 sessions)**

- 22 Dec (Tue, 2 h, Python only, hooked/guided, 5 attempted, stopped tired): Connect ropes: wrong (`heapify` for `heappop`, `min` for `x+y`). B negations: wrong (no flip, returned `heapq`). K-th largest stream: shape right, `h[0]` left blank. Meeting Rooms II: wrong (`A.heapify()`, pushed start, returned `h`). Path in directed graph: BFS idea right, no code, shown. Count reachable nodes: asked, not answered.
- 21 Dec (Mon, 2 h, 15 answered, Java 6 / Python 9, shuffled):
    - [P] Subset sum: clean, cold (no `K < 0` early return, harmless). [P] Count subarrays sum k: wrong, 3rd time (`{0: -1}`). [P] Reverse first k nodes: wrong, 3rd time (`or` for `and`, `A.next = head`, returned `A`). [P] Coin change: wrong (`range(1, amount)`, `dp[i] - coin`, no return), seed `[0] + [inf]*amount` correct. [P] Min squares: wrong, 3rd time (zero seed, `j` never incremented). [P] Inorder: clean, cold. [P] Stairs with 1/2/3 steps: shown (no idea). [P] Steps count with given sizes (twist): wrong (used `min` / `+1` instead of `+=`). [P] Min-sum grid with blocked `-1` cells: wrong (obstacles added into sums, no `-1` return); plain version was right.
    - [J] Count set bits: clean (first clean after 3 slips). [J] Count distinct: clean. [J] Middle of linked list: clean, cold. [J] Balanced brackets: wrong, 3rd time (inverted branch, `add(s)` instead of `push(c)`, `add` + `pop`, `!=` on Character, missing `}`). [J] Search in BST: right, slip (bare `return;`). [J] Pair sum (Set): right, slips (`A.length()` on an array, `target - a`).
- 19 Dec (Sat, 2 h, 15 answered + 1 asked but unanswered, Java 6 / Python 9, shuffled):
    - [P] Count subarrays sum k: wrong (seed `{0: -1}`). [P] Coin change: wrong, shown. [P] Min squares: wrong (inner loop started at `i`). [P] Reverse first k nodes: wrong. [P] Count zero-sum subarrays: clean, recognised. [P] Subsets: right, slip (`c[:]`). [P] Inorder: clean, cold. [P] Fibonacci: clean, cold. [P] Stairs 1/2/3: wrong (solved the 1-or-2 version).
    - [J] Balanced brackets: wrong. [J] Count set bits: right, slip (`&&`). [J] Excel column number: clean. [J] Search in BST: wrong. [J] Middle of linked list: wrong. [J] Count distinct: right, slip (`put` on a Set).
- Earlier: 18 Dec (16), 17 Dec (15, Java 6 / Python 9), 12 (8 Dec), 7 (9 Dec), 11 (10 Dec), 15 (12 Dec, Python), 16 (14 Dec original, no details). Study time recorded for 17-21 Dec (2 h each).

**Coverage checklist (added 21 Dec, from the logged sessions 17-21 Dec; earlier sessions have no detail)**

- Folder 6 (70%): asked so far = 6.3 DP 1D (Stairs, Min squares, Fibonacci), 6.5 coin change, 6.4 min-sum grid path. Asked 22 Dec: 6.1 Intro and Lab, 6.2 Meeting Rooms II, 6.6 Day1. NOT asked yet: 6.1.2 HeapSort and Greedy, 6.6 Day2, 6.7 Dijkstra and Topologic, 6.5 Knapsack 0-1 / unbounded, 6.4 Max Rectangle / Unique Paths / Unique BSTs. Ask these first, in 22-24 Dec.
- Folders 1-5 (30%), touched since 17 Dec: 5.3 (Excel), 5.4 (Subsets, Subset sum), 5.5 (Inorder), 5.6 (Search in BST), 5.8 (Invert tree), 5.9 (Longest zero-sum), 4.2 (Reverse first k, Middle node, Reverse list), 4.3 (Balanced brackets), 3.4 (Set bits), 3.7 (Count distinct, Pair sum, Count zero-sum, Count subarrays).
- NOT touched since 17 Dec (priority order): 5.1, 5.2, 5.7, then 4.1 Binary Search, 4.4 Queues, then 3.1, 3.2, 3.3, 3.5, 3.6, 3.8, 3.9, then 2.1-2.5, then 1.1-1.4 (1.4 only on 12 Dec). Permutations (5.4) never asked. Target: every one touched at least once by 31 Dec.

**Re-ask queue (no hints; open slips first, each stays until written clean; folder tag in brackets)**

1. Count subarrays with sum k [P] [f3]: wrong 3 times (18, 19, 21 Dec). Seed `{0: 1}` for COUNT maps; `{0: -1}` only for INDEX maps. Look up `sm - k` first, then store.
2. Reverse first k nodes [P] [f4]: wrong 3 times. `while A and count < k` (AND), then `head.next = A`, `return prev`.
3. Min squares [P] [f6]: wrong 3 times. `[0] + [inf]*A`, `j = 1; while j*j <= i: ...; j += 1`.
4. Coin change [P] [f6]: wrong 3 times (shown 19 Dec, wrong 21 Dec). Seed right on 21 Dec. `range(1, amount + 1)`, `dp[i] = min(dp[i], dp[i - coin] + 1)`, return `-1` if still `inf` (couldn't recall the return).
5. Stairs with 1/2/3 steps + steps with given sizes [P] [f6]: wrong on 19 Dec, shown on 21 Dec, twist wrong. Counting DP: `dp = [1] + [0]*n`, `dp[i] += dp[i - s]` with `i - s >= 0`. Min uses seed `inf` and `min`, counting uses seed `1`/`0` and `+=`. Read how many step sizes the question gives.
6. Balanced brackets [J] [f4]: wrong 3 times (19 Dec, 21 Dec twice counting 18 Dec). Map is closer -> opener. Closer: empty check, `pop()`, compare with `.equals`; opener: `push(c)` (never `add`, never `s`). `containsKey`, `toCharArray()`, `ArrayDeque`, final `isEmpty()`, close the `for` and the method.
7. Min-sum grid path with blocked cells [P] [f6]: plain version right, twist wrong (21 Dec). `INF`-filled table, skip `-1` cells, `min` over optional top and left, `-1` if the end is still `INF`.
8. Search in BST [J] [f5]: bare `return;` again 21 Dec (also 18 and 19 Dec). Logic right. `return null`.
9. Check pair sum [J] [f3]: right with slips 21 Dec (`A.length()` on an array, `target - a` undefined). Clean on 18 Dec. Array length has no parentheses; use `for (int x : A)`.
10. Subsets [P] [f5]: right, slip (`ans.append(cur[:])`). Twist: duplicates. Not asked 21 Dec.
11. Excel column number [P] [f5]: typo `ord('A)` still open (18 Dec). [J] clean on 19 Dec.
12. Count zero-sum subarrays [P] [f3]: clean on 19 Dec but recognised; cold check due.
13. Middle of linked list [J] [f4]: clean cold on 21 Dec (wrong 19 Dec). Twist still due: first middle for even length (`fast.next != null && fast.next.next != null`). Due 23-24 Dec.
14. Count set bits [J] [f3]: clean cold on 21 Dec after slips on 17, 18, 19 Dec. Due again 25-26 Dec. `A & 1`, `>>>=`.
15. Count distinct [J] [f3]: clean cold on 21 Dec (right with slip on 19 Dec). Due 25-26 Dec. Set uses `add`, Map uses `put`.
16. Subset sum [P] [f5]: clean cold on 21 Dec. Add the `K < 0` early return. Due 23-24 Dec, then 5-6 days later, then once in the final week.
17. Inorder traversal [P] [f5]: right cold on 19 and 21 Dec. Next 26-27 Dec, then once in the final week. Fibonacci [P] [f6] (right cold 19 Dec, wrong 18 Dec): still due, not asked 21 Dec.
18. Right cold on 18 Dec, overdue (not asked 21 Dec): Balanced brackets [P] [f4], Reverse linked list [J] [f4] (twist: recursive).
19. Python clean on 17 Dec, overdue: Invert tree [f5], Longest zero-sum subarray [f5] (twist: count).
20. Python right cold on 10 and 12 Dec, overdue: Count set bits [f3], Check pair sum [f3], Search in BST [f5], Fixed-size window max sum [f1]. Still shaky: Permutations with duplicates [f5] (medium).

**Added 22 Dec (folder 6, ask first on 23 Dec):** Count reachable nodes (BFS: Map, Line, Spread), then Path in directed graph, Connect ropes, B negations, K-th largest stream, Meeting Rooms II. All [P], hooked. Slips: `heapq.push` / `heapq.pop` / `heapq.heapop` (use `heappush`, `heappop`); `A.heapify()` (use `A.sort()` to sort).

**Slip patterns to watch (never deleted; every slip is flagged every time, no exceptions)**

- `=` instead of `+=` in DP and counting updates: 3 times before 18 Dec. 21 Dec: wrong update line in DP (`dp[i] - coin`; `min` / `+1` in a counting DP). Check every update and which template (min vs count) the question needs.
- Seeds and starting values: `{0: -1}` vs `{0: 1}` (3 times, 21 Dec again), `[0]*A` instead of `inf` for min DP (21 Dec), `count = 1`, DP table wrong size, `float` instead of a list, Fibonacci seed (fixed 19 Dec). Check the initial values on every DP or prefix problem. Coin change seed correct on 21 Dec.
- Loop control: `range(1, amount)` instead of `amount + 1` (new, 21 Dec); `j` never incremented in a `while` (new, 21 Dec); `or` instead of `and` in a loop condition (new, 21 Dec); a loop that never stops or runs past the end.
- Brackets: `return` placement: 4 times before 19 Dec. Unfinished or unclosed methods (Java): missing `return` / `}` on 19 Dec (middle node) and 21 Dec (brackets), twice now.
- Reconnecting pointers after a reversal: wrong ends (`A.next = head`, returned `A`) on 21 Dec.
- Inner helper defined but never called (Python): 2 times (17 and 18 Dec). Clean on 19 and 21 Dec (subsets, inorder). Tree recursion without a `null` check (Java, 17 Dec, fixed 18 Dec).
- Misreading the question: solved subset-sum-like for subsets, and 1-or-2 steps for 3 steps (19 Dec); treated the sizes version like coin change (min instead of count, 21 Dec); ignored blocked cells (21 Dec). Restate the problem before writing.
- Python habits in Java: `Char` (4 times), `int(c)`, `&&` for bitwise AND (3 times, clean on 21 Dec), `||` between objects (19 Dec) and inverted `||` condition on a stack (21 Dec), bare `return;` in a non-void method (4 times, again 21 Dec), `mp.add` (19 Dec), `s.put` on a Set (19 Dec), `new Deque`, `add` with `pop` (19 and 21 Dec), pushing a String instead of the char (21 Dec), `.contains` for `containsKey`, `toCharArray` without `()`, missing closing `}`, `while (A)`, `True` / `False` / `Null`, `Boolean`, uninitialised local, string iterated directly, `A.length()` on an array (21 Dec), an undefined variable (`a`, 21 Dec).
- Still to watch in Java: `length` vs `length()` vs `size()`, `int[]` vs `List<Integer>`, `Integer ==`, `Character ==` and `!=` (19 and 21 Dec; use `.equals`), overflow (use `long`), `List.remove(int)` vs `remove(Object)`, `Stack` vs `ArrayDeque`, `Arrays.sort` vs `Collections.sort`, comparator direction.

**Weak topics (ask more):** DP (21 Dec: 0 of 5 asked incl. grid; ~17 asked so far), prefix sum with a map (counting versions), linked list pointer reconnect (reverse first k), Java syntax habits, loop control and ranges, initial values and seeds, reading the question. Coverage gap: heaps, graphs, Dijkstra and topological sort (all folder 6) not asked yet.

**Pool notes (zip checked 21 Dec: 352 question files, 350 askable; folder 6 classes end 22 Dec, keep the new-file check)**

- +8 new files since the 17 Dec index: folder 6.7 Dijkstra and Topologic (Java solutions). Provisional ratings: medium = Possibility of Finishing, Topological Sort, Ways to Decode, Largest Distance between nodes of a Tree; medium-hard = Dijkstra, Another BFS, Perfect Numbers; hard = Flip Array. Added to the Pool Index.
- Graphs and DP ratings otherwise unchanged from 17 Dec.
- DP asks so far: about 17 (coin change, min squares, stairs and steps twist, grid with obstacles all asked again 19 or 21 Dec). Easy DP still unasked: Ways to send the signal. Core set not asked yet: Permutations.
- Can't be asked: 2.2 Bit Manipulation (folder empty; use 3.4); 3.9 "Q1 Largest Number" and "Q2 Factors sort" (empty files).