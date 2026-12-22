class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        n=len(A)

        good=sum(1 for x in A if x<=B)

        if good==0 or good==n:

            return 0

        bad=sum(1 for x in A[:good] if x>B)

        ans=bad

        for x in range(good,n):

            if A[x]>B:

                bad+=1

            if A[x-good]>B:

                bad-=1

            ans=min(ans,bad)

        return ans