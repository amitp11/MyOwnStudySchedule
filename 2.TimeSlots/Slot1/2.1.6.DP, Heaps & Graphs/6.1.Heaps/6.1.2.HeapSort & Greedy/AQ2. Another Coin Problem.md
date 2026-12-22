class Solution:

    def solve(self, A):

  

        ans = 0

  

        while A:

            ans += A % 5

            A //= 5

  

        return ans