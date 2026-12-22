import heapq

  

class Solution:

    def solve(self, A, B):

  

        n = len(A)

  

        heap = []

  

        for r in range(n):

            heapq.heappush(

                heap,

                (A[r][0], r, 0)

            )

  

        ans = -1

  

        for _ in range(B):

  

            val, r, c = heapq.heappop(heap)

  

            ans = val

  

            if c + 1 < len(A[r]):

                heapq.heappush(

                    heap,

                    (A[r][c + 1], r, c + 1)

                )

  

        return ans