class Solution:

    # @param A : string

    # @param B : string

    # @return an integer

    def numDistinct(self, A, B):

        MOD = 1000000007

  

        m = len(B)

  

        dp = [0] * (m + 1)

        dp[0] = 1

  

        for ch_a in A:

            for j in range(m - 1, -1, -1):

                if ch_a == B[j]:

                    dp[j + 1] = (dp[j + 1] + dp[j]) % MOD

  

        return dp[m]