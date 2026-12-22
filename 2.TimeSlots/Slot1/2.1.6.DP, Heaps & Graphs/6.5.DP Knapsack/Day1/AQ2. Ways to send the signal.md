class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        MOD = 10**9 + 7

  

        if A == 1:

            return 2

  

        prev2 = 1

        prev1 = 2

  

        for i in range(2, A + 1):

            curr = (prev1 + prev2) % MOD

            prev2 = prev1

            prev1 = curr

  

        return prev1