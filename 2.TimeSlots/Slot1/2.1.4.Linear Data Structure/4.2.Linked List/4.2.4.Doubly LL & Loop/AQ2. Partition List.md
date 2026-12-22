# Definition for singly-linked list.

# class ListNode:

#   def __init__(self, x):

#       self.val = x

#       self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @param B : integer

    # @return the head node in the linked list

    def partition(self, A, B):

  

        less_dummy = ListNode(0)

        greater_dummy = ListNode(0)

  

        less = less_dummy

        greater = greater_dummy

  

        curr = A

  

        while curr:

  

            if curr.val < B:

                less.next = curr

                less = less.next

            else:

                greater.next = curr

                greater = greater.next

  

            curr = curr.next

  

        greater.next = None

        less.next = greater_dummy.next

  

        return less_dummy.next