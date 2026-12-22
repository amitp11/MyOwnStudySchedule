class Solution:

    # @param A : list of strings

    # @return a strings

    def longestCommonPrefix(self, A):

        if not A:

            return ""

        prefix=A[0]

        for s in A[1:]:

            while not s.startswith(prefix):

                prefix=prefix[:-1]

                if not prefix:

                    return ""

        return prefix