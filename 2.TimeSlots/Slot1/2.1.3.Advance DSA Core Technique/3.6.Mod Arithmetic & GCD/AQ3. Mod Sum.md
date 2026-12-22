class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        MOD = 10**9 + 7

        freq = [0] * 1001

        for x in A:

            freq[x] += 1

        ans = 0

        for x in range(1, 1001):

            if freq[x] == 0:

                continue

            for y in range(1, 1001):

                if freq[y] == 0:

                    continue

                ans = (ans + (x % y) * freq[x] * freq[y]) % MOD

        return ans