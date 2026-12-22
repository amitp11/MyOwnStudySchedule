class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        def digit_sum(n):

            if n==0:

                return 0

            return (n%10)+digit_sum(n//10)

        def reduce_to_single(n):

            if n<10:

                return n

            return reduce_to_single(digit_sum(n))

        return 1 if reduce_to_single(A)==1 else 0