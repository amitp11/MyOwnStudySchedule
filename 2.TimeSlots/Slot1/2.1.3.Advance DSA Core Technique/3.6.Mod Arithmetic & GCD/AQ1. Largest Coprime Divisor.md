class Solution:

    # @param A : integer

    # @param B : integer

    # @return an integer

    def cpFact(self, A, B):

        while True:

            g=self.gcd(A,B)

            if g==1:

                break

            A//=g

        return A

    def gcd(self,a,b):

        while b:

            a,b=b,a%b

        return a