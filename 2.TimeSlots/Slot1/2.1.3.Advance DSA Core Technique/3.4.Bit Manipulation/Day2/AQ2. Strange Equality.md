class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        x=0

        bit=0

        temp=A

        while temp>0:

            if (temp&1)==0:

                x|=(1<<bit)

            bit+=1

            temp>>=1

        y=1

        while (y&A) or (y<=A):

            y<<=1

        return x^y