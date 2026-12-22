class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        freq={}

        for x in A:

            freq[x]=freq.get(x,0)+1

        result=0

        for x in freq:

            if freq[x]==1:

                result+=1

        return result