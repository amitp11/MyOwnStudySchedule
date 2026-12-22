class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        if len(A)<2:

            return -1

        first = second = float('-inf')

        for x in A:

            if x>first:

                first,second=x,first

            elif x<first and x>second:

                second=x

        return second if second!=float('-inf') else -1