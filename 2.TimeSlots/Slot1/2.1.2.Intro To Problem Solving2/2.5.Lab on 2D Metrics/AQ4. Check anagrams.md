class Solution:

    # @param A : string

    # @param B : string

    # @return an integer

    def solve(self, A, B):

        if len(A) != len(B):

            return 0

  

        freq = [0] * 26

  

        for ch in A:

            freq[ord(ch) - ord('a')] += 1

  

        for ch in B:

            freq[ord(ch) - ord('a')] -= 1

  

        for x in freq:

            if x != 0:

                return 0

  

        return 1