# Definition for singly-linked list.

# class ListNode:

#    def __init__(self, x):

#        self.val = x

#        self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @return an integer

    def solve(self, A):

        prev = None

        curr = A

        ans = 1

        def countCommon(a,b):

            count=0

            while a and b and a.val==b.val:

                count+=1

                a=a.next

                b=b.next

            return count

        while curr:

            nxt=curr.next

            curr.next = prev

            odd_len=2*countCommon(prev,nxt)+1

            ans=max(ans,odd_len)

            even_len=2*countCommon(curr,nxt)

            ans=max(ans,even_len)

            prev=curr

            curr=nxt

        return ans