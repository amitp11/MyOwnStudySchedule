"""

class ListNode:

    def __init__(self,x):

        self.val=x

        self.right=None

        self.down=None

"""

def merge(a, b):

  

    dummy = ListNode(0)

    curr = dummy

  

    while a and b:

  

        if a.val <= b.val:

            curr.down = a

            a = a.down

        else:

            curr.down = b

            b = b.down

  

        curr = curr.down

        curr.right = None

  

    if a:

        curr.down = a

    else:

        curr.down = b

  

    return dummy.down

  
  

def flatten(root):

  

    if not root or not root.right:

        return root

  

    root.right = flatten(root.right)

  

    return merge(root, root.right)