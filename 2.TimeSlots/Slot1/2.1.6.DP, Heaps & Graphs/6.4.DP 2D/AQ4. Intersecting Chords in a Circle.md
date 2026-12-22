class Solution:

    # @param A : integer

    # @return an integer

    def chordCnt(self, A):

        MOD = 1000000007

        dp = [0] * (A + 1)

        dp[0] = 1

  

        for i in range(1, A + 1):

            for j in range(i):

                dp[i] = (dp[i] + dp[j] * dp[i - j - 1]) % MOD

  

        return dp[A]