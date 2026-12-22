class Solution:

    def mice(self, A, B):

  

        A.sort()

        B.sort()

  

        ans = 0

  

        for mouse, hole in zip(A, B):

            ans = max(ans, abs(mouse - hole))

  

        return ans