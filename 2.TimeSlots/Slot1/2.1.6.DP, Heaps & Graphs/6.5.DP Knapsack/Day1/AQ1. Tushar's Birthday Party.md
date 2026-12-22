class Solution:

    # @param A : tuple of integers

    # @param B : tuple of integers

    # @param C : tuple of integers

    # @return an integer

    def solve(self, A, B, C):

        max_capacity = max(A)

        INF = float('inf')

  

        dp = [INF] * (max_capacity + 1)

        dp[0] = 0

  

        for i in range(1, max_capacity + 1):

            for j in range(len(B)):

                if B[j] <= i:

                    dp[i] = min(dp[i], dp[i - B[j]] + C[j])

  

        total = 0

  

        for capacity in A:

            total += dp[capacity]

  

        return total