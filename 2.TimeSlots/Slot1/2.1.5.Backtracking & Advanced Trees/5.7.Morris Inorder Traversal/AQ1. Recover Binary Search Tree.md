class Solution:

    # @param A : root node of tree

    # @return a list of integers

    def recoverTree(self, A):

        curr = A

        prev = first = second = None

        while curr:

            if curr.left is None:

                if prev and prev.val>curr.val:

                    if first is None:

                        first = prev

                    second=curr

                prev=curr

                curr=curr.right

            else:

                predecessor=curr.left

                while predecessor.right and predecessor.right!=curr:

                    predecessor = predecessor.right

                if predecessor.right is None:

                    predecessor.right=curr

                    curr=curr.left

                else:

                    predecessor.right=None

                    if prev and prev.val>curr.val:

                        if first is None:

                            first=prev

                        second=curr

                    prev=curr

                    curr=curr.right

        return sorted([first.val,second.val])