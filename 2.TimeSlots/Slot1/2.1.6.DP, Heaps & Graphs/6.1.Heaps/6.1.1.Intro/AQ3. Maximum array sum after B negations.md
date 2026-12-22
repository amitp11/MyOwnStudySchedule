import heapq

  

class Solution:

    def solve(self, A, B):

  

        heapq.heapify(A)

  

        for _ in range(B):

            x = heapq.heappop(A)

  

            heapq.heappush(A, -x)

  

        return sum(A)