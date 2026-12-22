class Solution:

    def solve(self, A):

        ans=0

        factor=1

        while factor<=A:

            lower=A%factor

            curr=(A//factor)%10

            higher=A//(factor*10)

  

            if curr==0:

                ans+=higher*factor

            elif curr==1:

                ans+=higher*factor+lower+1

            else:

                ans+=(higher+1)*factor

            factor*=10

        return ans