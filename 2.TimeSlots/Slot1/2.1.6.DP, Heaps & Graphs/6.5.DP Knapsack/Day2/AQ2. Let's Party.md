class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        MOD = 10003

  

        if A <= 2:

            return A

  

        dp = [0] * (A + 1)

        dp[1] = 1

        dp[2] = 2

  

        for i in range(3, A + 1):

            dp[i] = (dp[i - 1] + (i - 1) * dp[i - 2]) % MOD

  

        return dp[A]