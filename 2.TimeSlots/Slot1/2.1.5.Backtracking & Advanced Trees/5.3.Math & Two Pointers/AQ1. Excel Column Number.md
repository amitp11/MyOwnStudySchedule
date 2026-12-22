class Solution:

    # @param A : string

    # @return an integer

    def titleToNumber(self, A):

        result=0

        for ch in A:

            result=result*26+(ord(ch)-ord('A')+1)

        return result