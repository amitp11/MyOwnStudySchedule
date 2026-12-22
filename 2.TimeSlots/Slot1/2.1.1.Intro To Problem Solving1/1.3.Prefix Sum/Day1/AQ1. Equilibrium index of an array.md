class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        initsm=0

        totalsm=sum(A)

        for i,val in enumerate(A):

            if initsm==totalsm-val:

                return i

            totalsm-=val

            initsm+=val

        return -1