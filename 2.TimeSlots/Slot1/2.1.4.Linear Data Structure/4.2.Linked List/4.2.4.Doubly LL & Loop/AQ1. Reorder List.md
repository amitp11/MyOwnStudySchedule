# Definition for singly-linked list.

# class ListNode:

#   def __init__(self, x):

#       self.val = x

#       self.next = None

  

class Solution:

    # @param A : head node of linked list

    # @return the head node in the linked list

    def reorderList(self, A):

  

        if not A or not A.next:

            return A

  

        # Find middle

        slow = fast = A

  

        while fast.next and fast.next.next:

            slow = slow.next

            fast = fast.next.next

  

        # Reverse second half

        second = slow.next

        slow.next = None

  

        prev = None

  

        while second:

            nxt = second.next

            second.next = prev

            prev = second

            second = nxt

  

        second = prev

  

        # Merge

        first = A

  

        while second:

  

            t1 = first.next

            t2 = second.next

  

            first.next = second

            second.next = t1

  

            first = t1

            second = t2

  

        return A