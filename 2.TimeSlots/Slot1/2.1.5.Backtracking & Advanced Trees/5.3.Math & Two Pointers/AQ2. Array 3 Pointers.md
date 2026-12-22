class Solution:

    # @param A : tuple of integers

    # @param B : tuple of integers

    # @param C : tuple of integers

    # @return an integer

    def minimize(self, A, B, C):

        i=j=k=0

        ans=float('inf')

        while i<len(A) and j<len(B) and k<len(C):

            mn = min(A[i],B[j],C[k])

            mx = max(A[i],B[j],C[k])

            ans=min(ans,mx-mn)

            if mn==A[i]:

                i+=1

            elif mn==B[j]:

                j+=1

            else:

                k+=1

        return ans