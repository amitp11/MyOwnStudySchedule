from math import gcd

  

class Solution:

    # @param A : integer

    # @param B : integer

    # @param C : integer

    # @return an integer

    def solve(self, A, B, C):

  

        MOD = 1000000007

  

        lcm = (B * C) // gcd(B, C)

  

        low = 1

        high = A * min(B, C)

  

        while low < high:

  

            mid = (low + high) // 2

  

            count = (mid // B) + (mid // C) - (mid // lcm)

  

            if count < A:

                low = mid + 1

            else:

                high = mid

  

        return low % MOD