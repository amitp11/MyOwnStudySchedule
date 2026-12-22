class Solution:

    # @param A : list of integers

    # @param B : list of integers

    # @param C : list of integers

    # @param D : integer

    # @return an integer

    def solve(self, A, B, C, D):

        dp = [0] * (D + 1)

  

        for i in range(len(A)):

            value = A[i] * B[i]

            cost = C[i]

  

            for j in range(cost, D + 1):

                dp[j] = max(dp[j], dp[j - cost] + value)

  

        return dp[D]