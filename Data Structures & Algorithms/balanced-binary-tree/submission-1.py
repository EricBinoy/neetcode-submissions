class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        res = True

        def dfs(root):
            nonlocal res

            if not root:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            if abs(left - right) > 1:
                res = False

            return 1 + max(left, right)

        dfs(root)
        return res