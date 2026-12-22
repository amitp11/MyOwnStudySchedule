class Solution:

    # @param A : list of integers

    # @return a list of integers

    def solve(self, A):

        n=len(A)

        result=[1]*n

        pref = [1]*n

        suff = [1]*n

        for i in range(1,n):

            pref[i]=pref[i-1]*A[i-1]

        for i in range(n-2,-1,-1):

            suff[i]=suff[i+1]*A[i+1]

        for i in range(n):

            result[i]=pref[i]*suff[i]

        return result