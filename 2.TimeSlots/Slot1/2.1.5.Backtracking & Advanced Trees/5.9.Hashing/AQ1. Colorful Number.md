class Solution:

    # @param A : integer

    # @return an integer

    def colorful(self, A):

        digits=list(map(int,str(A)))

        seen=set()

        n=len(digits)

        for i in range(n):

            product = 1

            for j in range(i,n):

                product*=digits[j]

                if product in seen:

                    return 0

                seen.add(product)

        return 1