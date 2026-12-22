class Solution:

    # @param A : tuple of integers

    # @return an integer

    def maxProfit(self, A):

        minprice=float('inf')

        maxprofit=0

        for val in A:

            minprice=min(minprice,val)

            maxprofit=max(maxprofit,val-minprice)

        return maxprofit