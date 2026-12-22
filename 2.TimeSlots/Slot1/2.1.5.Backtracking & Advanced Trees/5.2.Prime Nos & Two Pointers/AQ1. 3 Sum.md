class Solution:

    def threeSumClosest(self, A, B):

        A.sort()

        n=len(A)

        closestsm = A[0]+A[1]+A[2]

        for i in range(n-2):

            left=i+1

            right=n-1

            while left<right:

                cursm = A[i]+A[left]+A[right]

                if abs(B-cursm)<abs(B-closestsm):

                    closestsm = cursm

                elif cursm<B:

                    left+=1

                elif cursm>B:

                    right-=1

                else:

                    return cursm

        return closestsm