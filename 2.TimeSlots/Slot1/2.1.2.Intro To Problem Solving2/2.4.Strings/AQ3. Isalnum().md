class Solution:

    # @param A : list of characters

    # @return an integer

    def solve(self, A):

        for ch in A:

            if not (

                ('A'<=ch<='Z') or

                ('a'<=ch<='z') or

                ('0'<=ch<='9')

            ):

                return 0

        return 1