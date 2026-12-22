class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        import math

        n = len(A)

  

        prefix = [0] * n

        suffix = [0] * n

  

        prefix[0] = A[0]

        for i in range(1, n):

            prefix[i] = math.gcd(prefix[i-1], A[i])

  

        suffix[n-1] = A[n-1]

        for i in range(n-2, -1, -1):

            suffix[i] = math.gcd(suffix[i+1], A[i])

  

        ans = 0

  

        for i in range(n):

            if i == 0:

                g = suffix[1]

            elif i == n-1:

                g = prefix[n-2]

            else:

                g = math.gcd(prefix[i-1], suffix[i+1])

  

            ans = max(ans, g)

  

        return ans