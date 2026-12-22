class Solution:

    # @param A : list of integers

    # @return a list of integers

    def solve(self, A):

        A.sort(key=lambda x: (x // 10 % 10, -x))

        return A