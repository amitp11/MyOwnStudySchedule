class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        totaleven = sum(A[0::2])

        totalodd = sum(A[1::2])

        prefixeven=prefixodd=ans=0

        for i,val in enumerate(A):

            if i%2==0:

                totaleven-=val

            else:

                totalodd-=val

            if prefixeven+totalodd==prefixodd+totaleven:

                ans+=1

            if i%2==0:

                prefixeven+=val

            else:

                prefixodd+=val

	        return ans