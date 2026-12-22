class Solution:

    # @param A : integer

    # @param B : integer

    # @param C : integer

    # @return an integer

    def solve(self, A, B, C):

        l=self.lcm(B,C)

        return A//l

    def lcm(self,a,b):

        return (a*b)//self.gcd(a,b)

    def gcd(self,a,b):

        while b:

            a,b=b,a%b

        return a