class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        pfs = [0]*(A+1)

        for i in range(2,A+1):

            if pfs[i]==0:

                for j in range(i,A+1,i):

                    pfs[j]+=1

        ans=0

        for i in range(2,A+1):

            if pfs[i]==2:

                ans+=1

        return ans