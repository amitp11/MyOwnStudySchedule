class Solution:

    # @param A : list of integers

    # @param B : integer

    # @param C : integer

    # @param D : integer

    # @return an integer

    def solve(self, A, B, C, D):

        n = len(A)

  

        dp1 = [0] * n

        dp2 = [0] * n

        dp3 = [0] * n

  

        dp1[0] = A[0] * B

  

        for i in range(1, n):

            dp1[i] = max(dp1[i-1], A[i] * B)

  

        dp2[0] = dp1[0] + A[0] * C

  

        for i in range(1, n):

            dp2[i] = max(dp2[i-1], dp1[i] + A[i] * C)

  

        dp3[0] = dp2[0] + A[0] * D

  

        for i in range(1, n):

            dp3[i] = max(dp3[i-1], dp2[i] + A[i] * D)

  

        return dp3[-1]