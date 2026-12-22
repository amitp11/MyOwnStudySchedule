class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        n=len(A)

        maxval=max(A)

        minval=min(A)

        ans=n

        lastmax=lastmin=-1

        for i,val in enumerate(A):

            if val==maxval:

                lastmax=i

                if lastmin!=-1:

                    ans=min(ans,i-lastmin+1)

            if val==minval:

                lastmin=i

                if lastmax!=-1:

                    ans=min(ans,i-lastmax+1)

        return ans