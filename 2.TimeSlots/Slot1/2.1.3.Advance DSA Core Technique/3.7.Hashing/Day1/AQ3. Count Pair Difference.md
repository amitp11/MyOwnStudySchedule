class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        MOD=10**9+7

        freq={}

        for x in A:

            freq[x]=freq.get(x,0)+1

        ans=0

        for x in freq:

            need=x-B

            if need in freq:

                ans=(ans+freq[x]*freq[need])%MOD

        return ans