class Solution:

    # @param A : string

    # @return a list of integers

    def flip(self, A):

        n=len(A)

        result=[]

        for ch in A:

            if ch=="0":

                result.append(1)

            else:

                result.append(-1)

        cursm=bestsm=start=0

        ans=[]

        for i in range(n):

            cursm+=result[i]

            if cursm>bestsm:

                bestsm=cursm

                ans=[start+1,i+1]

            if cursm<0:

                cursm=0

                start=i+1

        return ans