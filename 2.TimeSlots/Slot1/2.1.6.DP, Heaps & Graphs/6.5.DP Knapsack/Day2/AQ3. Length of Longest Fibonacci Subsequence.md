class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        n = len(A)

  

        index = {x: i for i, x in enumerate(A)}

        dp = [[2] * n for _ in range(n)]

  

        ans = 0

  

        for j in range(n):

            for k in range(j + 1, n):

                need = A[k] - A[j]

  

                if need < A[j] and need in index:

                    i = index[need]

                    dp[j][k] = dp[i][j] + 1

  

                ans = max(ans, dp[j][k])

  

        return ans if ans >= 3 else 0