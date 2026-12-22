from collections import defaultdict

class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        MOD=1000000007

        freq=defaultdict(int)

        freq[0]=1

        prefix=ans=0

        for num in A:

            prefix+=num

            ans+=freq[prefix]

            freq[prefix]+=1

        return ans%MOD