class Solution:

    # @param A : list of integers

    # @return an integer

    def cntBits(self, A):

        MOD = 10**9 + 7

        n = len(A)

        ans = 0

        for bit in range(32):

            ones = 0

            for x in A:

                if x & (1 << bit):

                    ones += 1

            zeros = n - ones

            ans = (ans + 2 * ones * zeros) % MOD

        return ans