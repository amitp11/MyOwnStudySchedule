class Solution:

    # @param A : string

    # @return an integer

    def solve(self, A):

        vowel=set("aeiouAEIOU")

        n=len(A)

        ans=0

        for i,ch in enumerate(A):

            if ch in vowel:

                ans=(ans+(n-i))%10003

        return ans