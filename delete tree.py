class Node:
    def __init__(self,item):
        self.item = item
        self.left = None
        self.right = None
root = Node(50)    
root.left = Node(30)
root.left.right = Node(20)
root.left.left = Node(10)   
root.right = Node(60)
root.right.left = Node(51)
root.right.right = Node(61)


def delete(root,key):
    if root is None:
        return root
    if root.item < key:
        root.left = delete(root.left,key)
    elif root.item > key:
        root.right = delete(root.right,key)
    else:
        if root.left is None:
            temp = root.right
            root = None
            return temp
        elif root.right is None:
            temp = root.left
            root = None
            return temp

#delete(root,61)
def inorder(node):
    if node:
        inorder(node.left)
        print(node.item)
        inorder(node.right)
        
inorder(root)