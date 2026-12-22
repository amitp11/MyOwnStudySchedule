# Definition for singly-linked list.

# class ListNode:

#   def __init__(self, x):

#       self.val = x

#       self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @param B : integer

    # @return the head node in the linked list

    def removeNthFromEnd(self, A, B):

  

        fast = A

  

        for _ in range(B):

            if fast:

                fast = fast.next

            else:

                return A.next

  

        if fast is None:

            return A.next

  

        slow = A

  

        while fast.next:

            slow = slow.next

            fast = fast.next

  

        slow.next = slow.next.next

  

        return A