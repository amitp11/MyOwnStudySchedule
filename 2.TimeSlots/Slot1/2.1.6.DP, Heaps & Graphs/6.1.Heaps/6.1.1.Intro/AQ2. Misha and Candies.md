import heapq

  

class Solution:

    def solve(self, A, B):

  

        heapq.heapify(A)

  

        ans = 0

  

        while A:

  

            x = heapq.heappop(A)

  

            if x > B:

                break

  

            eat = x // 2

            ans += eat

  

            remain = x - eat

  

            if not A:

                break

  

            y = heapq.heappop(A)

            y += remain

  

            heapq.heappush(A, y)

  

        return ans