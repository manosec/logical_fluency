from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __str__(self):
        return f"{self.val}"
    
A = TreeNode(1)
B = TreeNode(2)
C = TreeNode(3)
D = TreeNode(4)
E = TreeNode(5)
F = TreeNode(10)

A.left = B
A.right = C
B.left = D
B.right = E
C.left = F

#Pre-Order Traversal Iterative: node -> left -> right
def pre_order(node):
    stack = [node]
    while stack:
        crt_node = stack.pop()
        
        print(crt_node)
        if crt_node.right: stack.append(crt_node.right)
        if crt_node.left: stack.append(crt_node.left)
        
# pre_order(A
def level_order(node):
    queue = deque()
    queue.append(node)
    
    while queue:
        crt_node = queue.popleft()
        print(crt_node)
        if crt_node.left: queue.append(crt_node.left)
        if crt_node.right: queue.append(crt_node.right)
        
# level_order(A)
def pre_order_recursive(node):
    if not node:
        return False
    print(node)
    pre_order_recursive(node.left)
    pre_order_recursive(node.right)

def in_order(node):
    if not node:
        return False
    
    in_order(node.left)
    print(node)
    in_order(node.right)

def post_order(node):
    if not node:
        return False
    
    in_order(node.left)
    in_order(node.right)
    print(node)
    

pre_order_recursive(A)
print("\n")
in_order(A)
print("\n")
post_order(A)

#Search
#O(log n)
def search(node, target):
    if not node:
        return False
    
    if node.val == target:
        return True
    
    if(target < node.val): return search(node.left, target)
    else: return search(node.right, target)
    
    
print("\n")
print(search(A, 3))

#search - O(n)

def search_all(node, target):
    if not node:
        return False
    
    if node.val == target:
        return True 
    return search_all(node.left, target) or search_all(node.right, target)

print("\n")
print(search_all(A, 4)) 