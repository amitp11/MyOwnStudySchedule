class Solution:

    # @param A : string

    # @return a list of strings

    def letterCombinations(self, A):

        mp = { '0':'0','1':'1','2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}

        res=[]

        def bktrk(curr,start):

            if curr==len(A):

                res.append(start)

                return

            for ch in mp[A[curr]]:

                bktrk(curr+1,start+ch)

        bktrk(0,"")

        return res