import heapq

  

class Solution:

    def solve(self, A, B):

  

        n = len(A)

  

        heap = []

  

        curr = A[:]

  

        for i in range(n):

            heapq.heappush(heap, (A[i] + A[i], i))

  

        for _ in range(B):

            nxt, idx = heapq.heappop(heap)

  

            curr[idx] += A[idx]

  

            heapq.heappush(

                heap,

                (curr[idx] + A[idx], idx)

            )

  

        return max(curr)