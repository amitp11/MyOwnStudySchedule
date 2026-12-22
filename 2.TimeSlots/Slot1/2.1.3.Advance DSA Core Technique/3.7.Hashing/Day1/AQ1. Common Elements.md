# Do not write code to include libraries, main() function or accept any input from the console.

# Initialization code is already written and hidden from you. Do not write code for it again.

class Solution:

    # @param A : list of integers

    # @param B : list of integers

    # @return a list of integers

    def solve(self, A, B):

        freqA = {}

        freqB = {}

        for x in A:

            freqA[x]=freqA.get(x,0)+1

        for x in B:

            freqB[x]=freqB.get(x,0)+1

        ans=[]

        for x in freqA:

            if x in freqB:

                ans.extend([x]*min(freqA[x],freqB[x]))

        return ans