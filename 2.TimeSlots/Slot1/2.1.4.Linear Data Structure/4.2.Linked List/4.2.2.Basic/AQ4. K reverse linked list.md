# Definition for singly-linked list.

# class ListNode:

#   def __init__(self, x):

#       self.val = x

#       self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @param B : integer

    # @return the head node in the linked list

    def reverseList(self, A, B):

  

        curr = A

        prev = None

        count = 0

  

        while curr and count < B:

            nxt = curr.next

            curr.next = prev

            prev = curr

            curr = nxt

            count += 1

  

        if curr:

            A.next = self.reverseList(curr, B)

  

        return prev