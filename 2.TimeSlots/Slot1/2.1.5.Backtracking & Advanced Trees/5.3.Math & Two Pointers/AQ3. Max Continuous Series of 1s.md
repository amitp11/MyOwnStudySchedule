class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return a list of integers

    def maxone(self, A, B):

        left=zeros=0

        beststart=bestlen=0

        for right in range(len(A)):

            if A[right]==0:

                zeros+=1

            while zeros>B:

                if A[left]==0:

                    zeros-=1

                left+=1

            curlen=right-left+1

            if curlen>bestlen:

                bestlen=curlen

                beststart=left

        return list(range(beststart,beststart+bestlen))