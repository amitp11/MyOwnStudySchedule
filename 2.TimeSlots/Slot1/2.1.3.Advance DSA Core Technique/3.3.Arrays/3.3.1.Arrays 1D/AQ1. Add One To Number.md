class Solution:

    # @param A : list of integers

    # @return a list of integers

    def plusOne(self, A):

        n=len(A)

        for i in range(n-1,-1,-1):

            if A[i]<9:

                A[i]+=1

                break

            A[i]=0

        else:

            A=[1]+A

        i=0

        while i<len(A) and A[i]==0:

            i+=1

        return A[i:]