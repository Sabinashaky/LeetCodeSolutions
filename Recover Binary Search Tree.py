class Solution:
    def recoverTree(self, root):

        values = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            values.append(node)
            inorder(node.right)

        inorder(root)

        first = None
        second = None

        for i in range(len(values) - 1):

            if values[i].val > values[i + 1].val:

                if first is None:
                    first = values[i]

                second = values[i + 1]

        first.val, second.val = second.val, first.val
