# Definition for singly-linked list.

# class ListNode:

#   def __init__(self, x):

#       self.val = x

#       self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @param B : integer

    # @param C : integer

    # @return the head node in the linked list

    def reverseBetween(self, A, B, C):

  

        if not A or B == C:

            return A

  

        dummy = ListNode(0)

        dummy.next = A

  

        prev = dummy

  

        # Move prev to node before position B

        for _ in range(B - 1):

            prev = prev.next

  

        curr = prev.next

  

        # Reverse nodes from B to C

        for _ in range(C - B):

            temp = curr.next

            curr.next = temp.next

            temp.next = prev.next

            prev.next = temp

  

        return dummy.next