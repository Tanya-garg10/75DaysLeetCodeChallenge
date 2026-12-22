from collections import deque
from typing import Optional

try:
    TreeNode  
except NameError:
    class TreeNode:  
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

class Codec:
    NULL = "#"
    SEP = ","

    def serialize(self, root: Optional[TreeNode]) -> str:
        tokens = []

        def dfs(node):
            if node is None:
                tokens.append(self.NULL)
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return self.SEP.join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        tokens = deque(data.split(self.SEP))

        def build():
            token = tokens.popleft()
            if token == self.NULL:
                return None
            node = TreeNode(int(token))
            node.left = build()
            node.right = build()
            return node

        return build()