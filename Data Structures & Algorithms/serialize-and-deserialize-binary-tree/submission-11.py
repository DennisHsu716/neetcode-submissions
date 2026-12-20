class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def dfs(node:Optional[TreeNode]):
            nonlocal res 
	#如果遇到None 要回傳N
            if not node: 
                res.append("N")
                return 
            
            res.append(str(node.val)) 
            left = dfs(node.left)
            right = dfs(node.right)
        
        dfs(root)
        return ','.join(res) 
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        value = data.split(",") 
        index = 0
        def dfs():
            nonlocal value, index
            if value[index] == "N": 
                index += 1
                return None 
                
            
            rootVal = value[index]
            index += 1
            root = TreeNode(int(rootVal))
            root.left = dfs()
            root.right = dfs()
            
            return root
        return dfs()