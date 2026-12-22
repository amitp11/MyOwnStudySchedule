class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        MOD = 10**9 + 7

        n = len(A)

        total = n * (n + 1) // 2

        ans = 0  

        for b in range(32):

            off = 0

            length = 0

  

            for x in A:

                if (x >> b) & 1 == 0:

                    length += 1

                else:

                    off += length * (length + 1) // 2

                    length = 0

  

            off += length * (length + 1) // 2

  

            on = total - off

            ans = (ans + on * (1 << b)) % MOD

  

        return ans